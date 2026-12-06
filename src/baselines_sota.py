"""
Modern SOTA RUL Baselines for Reviewer #2 Benchmarking:
1. FactorizedFNO (Tran et al., ICLR 2023) - Separable 1D Fourier factorization
2. PatchTST (Nie et al., ICLR 2023) - Channel-independent patched Transformer
3. TimesNet (Wu et al., ICLR 2023) - Multi-period FFT 2D temporal variation blocks
4. GNN_RUL - Sensor-graph message passing + temporal GRU
5. DeepEnsembleRUL - 5-member ensemble for uncertainty / symmetric conformal baseline
"""
import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np


class FactorizedSpectralLayer1D(nn.Module):
    def __init__(self, width: int, modes: int = 16):
        super().__init__()
        self.width = width
        self.modes = modes
        scale = 1.0 / (width * width)
        self.weights = nn.Parameter(scale * torch.randn(modes, width, width, dtype=torch.cfloat))
        self.mlp = nn.Sequential(
            nn.Conv1d(width, width, 1),
            nn.GELU(),
            nn.Conv1d(width, width, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, C, T)
        B, C, T = x.shape
        x_ft = torch.fft.rfft(x.float().contiguous(), dim=-1)
        m = min(self.modes, x_ft.size(-1))
        out_ft = torch.zeros_like(x_ft)
        out_ft[:, :, :m] = torch.einsum("bct,tcd->bdt", x_ft[:, :, :m], self.weights[:m])
        x_spec = torch.fft.irfft(out_ft, n=T, dim=-1).to(x.dtype)
        return x + self.mlp(x_spec)


class FactorizedFNO(nn.Module):
    """Factorized Fourier Neural Operator (F-FNO) baseline."""
    def __init__(self, in_channels: int = 14, width: int = 48, modes: int = 16, n_layers: int = 4):
        super().__init__()
        self.lift = nn.Conv1d(in_channels, width, 1)
        self.layers = nn.ModuleList([FactorizedSpectralLayer1D(width, modes) for _ in range(n_layers)])
        self.head = nn.Sequential(
            nn.Linear(width, 64),
            nn.GELU(),
            nn.Linear(64, 3),  # [q_low, q_med, q_high]
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, T, C)
        h = self.lift(x.transpose(1, 2))
        for layer in self.layers:
            h = layer(h)
        pooled = h.mean(dim=-1)
        out = self.head(pooled)
        return torch.clamp(out, min=0.0)


class PatchTST(nn.Module):
    """Channel-independent Patched Time-Series Transformer (Nie et al., ICLR 2023)."""
    def __init__(self, in_channels: int = 14, seq_len: int = 30, patch_len: int = 6, stride: int = 3, d_model: int = 48):
        super().__init__()
        self.in_channels = in_channels
        self.patch_len = patch_len
        self.stride = stride
        n_patches = max(1, (seq_len - patch_len) // stride + 1)
        self.patch_proj = nn.Linear(patch_len, d_model)
        self.pos_emb = nn.Parameter(torch.randn(1, n_patches, d_model) * 0.02)
        enc_layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=4, dim_feedforward=96, dropout=0.1, batch_first=True, activation="gelu"
        )
        self.encoder = nn.TransformerEncoder(enc_layer, num_layers=2)
        self.head = nn.Sequential(
            nn.Linear(in_channels * d_model, 64),
            nn.GELU(),
            nn.Linear(64, 3),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, T, C)
        B, T, C = x.shape
        if T < self.patch_len:
            x = F.pad(x, (0, 0, 0, self.patch_len - T))
            T = self.patch_len
        patches = x.unfold(dimension=1, size=self.patch_len, step=self.stride)  # (B, N_p, C, P)
        B, N_p, C, P = patches.shape
        patches = patches.permute(0, 2, 1, 3).reshape(B * C, N_p, P)
        z = self.patch_proj(patches) + self.pos_emb[:, :N_p, :]
        z = self.encoder(z).mean(dim=1).reshape(B, C * z.size(-1))
        return torch.clamp(self.head(z), min=0.0)


class TimesNetBlock(nn.Module):
    def __init__(self, d_model: int = 48, top_k: int = 2):
        super().__init__()
        self.top_k = top_k
        self.conv2d = nn.Sequential(
            nn.Conv2d(d_model, d_model, kernel_size=3, padding=1),
            nn.GELU(),
            nn.Conv2d(d_model, d_model, kernel_size=3, padding=1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, T, D)
        B, T, D = x.shape
        xf = torch.fft.rfft(x.float().contiguous(), dim=1)
        amp = xf.abs().mean(dim=(0, 2))
        amp[0] = 0.0
        k = min(self.top_k, max(1, len(amp) - 1))
        _, top_idx = torch.topk(amp, k)
        res = torch.zeros_like(x)
        for idx in top_idx:
            freq = max(1, int(idx.item()))
            period = max(2, T // freq)
            pad_len = (period - (T % period)) % period
            xp = F.pad(x, (0, 0, 0, pad_len)) if pad_len > 0 else x
            n_rows = xp.size(1) // period
            x2d = xp.reshape(B, n_rows, period, D).permute(0, 3, 1, 2)
            out2d = self.conv2d(x2d).permute(0, 2, 3, 1).reshape(B, n_rows * period, D)[:, :T, :]
            res = res + out2d / k
        return x + res


class TimesNetRUL(nn.Module):
    """TimesNet multi-period 2D variation baseline (Wu et al., ICLR 2023)."""
    def __init__(self, in_channels: int = 14, d_model: int = 48, n_layers: int = 2):
        super().__init__()
        self.embed = nn.Linear(in_channels, d_model)
        self.blocks = nn.ModuleList([TimesNetBlock(d_model) for _ in range(n_layers)])
        self.head = nn.Sequential(
            nn.Linear(d_model, 64),
            nn.GELU(),
            nn.Linear(64, 3),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.embed(x)
        for blk in self.blocks:
            h = blk(h)
        return torch.clamp(self.head(h.mean(dim=1)), min=0.0)


class GNN_RUL(nn.Module):
    """Spatio-temporal Sensor Graph Neural Network for RUL."""
    def __init__(self, in_channels: int = 14, hidden_dim: int = 48):
        super().__init__()
        self.node_proj = nn.Linear(1, 16)
        self.adj_logits = nn.Parameter(torch.randn(in_channels, in_channels) * 0.1)
        self.gru = nn.GRU(in_channels * 16, hidden_dim, batch_first=True)
        self.head = nn.Sequential(
            nn.Linear(hidden_dim, 64),
            nn.GELU(),
            nn.Linear(64, 3),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, T, C)
        B, T, C = x.shape
        adj = F.softmax(self.adj_logits, dim=-1)  # (C, C)
        node_feat = self.node_proj(x.unsqueeze(-1))  # (B, T, C, 16)
        agg = torch.einsum("cd,btdh->btch", adj, node_feat).reshape(B, T, C * 16)
        _, h_last = self.gru(agg)
        return torch.clamp(self.head(h_last.squeeze(0)), min=0.0)
