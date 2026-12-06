"""
Fix caption string concatenation in apply_master_dropin_replacements_omml.py
"""
fpath = "research3/scripts/apply_master_dropin_replacements_omml.py"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

# Replace literal \n in Figure 9 caption
text = text.replace(
    '"(a) Additive White Gaussian Noise (AWGN) stress testing from $\\text{SNR} = -5\\text{ dB}$ to $+20\\text{ dB}$ "\\n        "demonstrating robust, graceful degradation of LR-PI-FNO compared to catastrophic baseline drift; "',
    '"(a) Additive White Gaussian Noise (AWGN) stress testing from $\\\\text{SNR} = -5\\\\text{ dB}$ to $+20\\\\text{ dB}$ "\n        "demonstrating robust, graceful degradation of LR-PI-FNO compared to catastrophic baseline drift; "'
)

text = text.replace(
    '"(c) Frequency-domain Sobolev low-pass attenuation power spectrum $|u(k)|^2$ penalizing unphysical high-frequency "\\n        "noise modes via $-k^2$ spectral regularization; (d) Multi-channel gas-path sensor correlation and degradation sensitivity matrix."',
    '"(c) Frequency-domain Sobolev low-pass attenuation power spectrum $|u(k)|^2$ penalizing unphysical high-frequency "\n        "noise modes via $-k^2$ spectral regularization; (d) Multi-channel gas-path sensor correlation and degradation sensitivity matrix."'
)

# Replace literal \n in Figure 10 caption
text = text.replace(
    '"(b) Real-time execution latency breakdown waterfall ($0.3 + 0.1 + 1.2 + 0.8 = 2.4\\text{ ms}$) operating well within industrial "\\n        "hard-real-time deadlines ($10.0\\text{ ms}$ inner loop, $100.0\\text{ ms}$ SCADA telemetry frame); "\\n        "(c) Edge hardware resource profiling (VRAM footprint and inference latency) across Tucker compression ranks."',
    '"(b) Real-time execution latency breakdown waterfall ($0.3 + 0.1 + 1.2 + 0.8 = 2.4\\\\text{ ms}$) operating well within industrial "\n        "hard-real-time deadlines ($10.0\\\\text{ ms}$ inner loop, $100.0\\\\text{ ms}$ SCADA telemetry frame); "\n        "(c) Edge hardware resource profiling (VRAM footprint and inference latency) across Tucker compression ranks."'
)

with open(fpath, "w", encoding="utf-8") as f:
    f.write(text)

print("[SUCCESS] Fixed caption syntax in apply_master_dropin_replacements_omml.py")
