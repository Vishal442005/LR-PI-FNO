import os

script_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py"
backup_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py.bak2"

with open(script_path, "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()

print(f"Read {len(lines)} lines from original script.")

# Let's verify key anchor lines:
assert "4.1 Gradient-Free Latent Ensemble Kalman Inversion (Latent EKI)" in lines[700], f"Line 701 mismatch: {lines[700]}"
assert "Figure8_Online_EKI_SelfCalibration.png" in lines[743], f"Line 744 mismatch: {lines[743]}"
assert "Figure5_Calibration_Reliability_Curves.png" in lines[776], f"Line 777 mismatch: {lines[776]}"
assert "Figure10_Prescriptive_Derating_Pareto.png" in lines[814], f"Line 815 mismatch: {lines[814]}"
assert "Figure4_RunToFailure_Trajectories_ACQR.png" in lines[884], f"Line 885 mismatch: {lines[884]}"
assert "Figure6_SuperResolution_Invariance.png" in lines[896], f"Line 897 mismatch: {lines[896]}"
assert "Figure7_CrossLoad_Generalization_tSNE.png" in lines[906], f"Line 907 mismatch: {lines[906]}"
assert "Figure9_Prognostic_Horizon_Convergence.png" in lines[990], f"Line 991 mismatch: {lines[990]}"
assert "Table 3." in lines[1013], f"Line 1014 mismatch: {lines[1013]}"

print("All anchor lines verified successfully!")
