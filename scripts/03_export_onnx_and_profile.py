import os
import sys
import time
import torch
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.lr_pi_fno_model import LR_PI_FNO

def export_and_benchmark():
    print("=" * 70)
    print("LR-PI-FNO PRODUCTION EDGE EXPORT & BENCHMARK SUITE")
    print("=" * 70)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Target Execution Device: {device} ({torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'})")

    # Load model
    model = LR_PI_FNO(in_channels=14, hidden_dim=64, modes=16, tucker_rank=(8, 8, 8), num_layers=4, spatial_points=64)
    checkpoint_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "checkpoints", "lr_pi_fno_best.pt")
    
    if os.path.exists(checkpoint_path):
        state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
        model.load_state_dict(state_dict)
        print(f"Loaded trained checkpoint: {checkpoint_path}")
    else:
        print("Using initialized model weights for export.")

    model.eval()
    model.to(device)

    # Benchmark PyTorch FP16 and FP32 latency
    dummy_input = torch.randn(1, 30, 14, device=device)
    
    # Warmup
    for _ in range(50):
        with torch.no_grad():
            _ = model(dummy_input)
    if torch.cuda.is_available():
        torch.cuda.synchronize()

    # PyTorch FP32 Latency
    n_iters = 300
    t0 = time.perf_counter()
    with torch.no_grad():
        for _ in range(n_iters):
            _ = model(dummy_input)
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    latency_fp32 = (time.perf_counter() - t0) / n_iters * 1000.0
    print(f"[PyTorch FP32] Mean Inference Latency: {latency_fp32:.2f} ms")

    # PyTorch FP16 Latency
    if torch.cuda.is_available():
        t0 = time.perf_counter()
        with torch.no_grad():
            with torch.amp.autocast('cuda'):
                for _ in range(n_iters):
                    _ = model(dummy_input)
            torch.cuda.synchronize()
        latency_fp16 = (time.perf_counter() - t0) / n_iters * 1000.0
        print(f"[PyTorch FP16 AMP] Mean Inference Latency: {latency_fp16:.2f} ms")
    else:
        latency_fp16 = latency_fp32

    # Export to TorchScript for production edge deployment
    class RULPredictor(torch.nn.Module):
        def __init__(self, m):
            super().__init__()
            self.m = m
        def forward(self, x):
            rul, _ = self.m(x)
            return rul

    predictor = RULPredictor(model).to(device)
    traced_model = torch.jit.trace(predictor, dummy_input, check_trace=False)
    
    traced_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "checkpoints", "lr_pi_fno_edge_traced.pt")
    torch.jit.save(traced_model, traced_path)
    print(f"\nTorchScript production model saved: {traced_path} ({os.path.getsize(traced_path) / 1024:.1f} KB)")

    # Benchmark TorchScript on CUDA
    for _ in range(50):
        with torch.no_grad():
            _ = traced_model(dummy_input)
    if torch.cuda.is_available():
        torch.cuda.synchronize()

    t0 = time.perf_counter()
    with torch.no_grad():
        for _ in range(n_iters):
            _ = traced_model(dummy_input)
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    latency_traced_cuda = (time.perf_counter() - t0) / n_iters * 1000.0
    print(f"[TorchScript Edge CUDA] Mean Inference Latency: {latency_traced_cuda:.2f} ms")

    # Sample output check on CUDA
    sample_quantiles = traced_model(dummy_input).cpu().detach().numpy()[0]
    print(f"Sample Calibrated Quantiles [q0.025, q0.50, q0.975]: {sample_quantiles.round(2)}")

    # Benchmark TorchScript on CPU with fresh model clone
    model_cpu = LR_PI_FNO(in_channels=14, hidden_dim=64, modes=16, tucker_rank=(8, 8, 8), num_layers=4, spatial_points=64)
    if os.path.exists(checkpoint_path):
        model_cpu.load_state_dict(state_dict)
    model_cpu.eval().to("cpu")
    predictor_cpu = RULPredictor(model_cpu)
    dummy_cpu = torch.randn(1, 30, 14, device="cpu")
    traced_cpu = torch.jit.trace(predictor_cpu, dummy_cpu, check_trace=False)
    
    for _ in range(20):
        with torch.no_grad():
            _ = traced_cpu(dummy_cpu)
            
    t0 = time.perf_counter()
    with torch.no_grad():
        for _ in range(n_iters):
            _ = traced_cpu(dummy_cpu)
    latency_traced_cpu = (time.perf_counter() - t0) / n_iters * 1000.0
    print(f"[TorchScript Edge CPU]  Mean Inference Latency: {latency_traced_cpu:.2f} ms")

    print("=" * 70)
    print("Edge hardware profiling and serialization completed successfully!")

if __name__ == "__main__":
    export_and_benchmark()
