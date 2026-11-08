import numpy as np
from typing import Dict, Tuple

class PrescriptiveCMDPController:
    """
    Constrained Markov Decision Process (CMDP) Prescriptive Controller.
    Takes the conservative lower-bound 95% Conformal RUL and estimated internal contact stress
    to trigger:
    1. Condition-Based Maintenance Actions (Normal, Inspect/Schedule, Emergency Shutdown)
    2. Dynamic Operational Load Derating (5% to 15% RPM reduction)
    """
    def __init__(
        self,
        nominal_rpm: float = 1800.0,
        inspection_threshold_cycles: float = 25.0,
        emergency_threshold_cycles: float = 8.0,
        c_preventive: float = 2500.0,     # Scheduled preventive maintenance cost ($)
        c_catastrophic: float = 35000.0,  # Unplanned catastrophic breakdown cost ($)
        c_derate_per_pct: float = 15.0    # Minor production throughput loss per % derated ($/hr)
    ):
        self.nominal_rpm = nominal_rpm
        self.inspection_threshold = inspection_threshold_cycles
        self.emergency_threshold = emergency_threshold_cycles
        self.c_preventive = c_preventive
        self.c_catastrophic = c_catastrophic
        self.c_derate_per_pct = c_derate_per_pct

    def evaluate_decision(
        self,
        rul_lower_95: float,
        contact_stress_mpa: float = 650.0,
        current_cycle: int = 100
    ) -> Dict[str, float]:
        """
        Computes prescriptive action and life-extension benefit.
        """
        rul_lo = max(0.0, float(rul_lower_95))
        
        # 1. Maintenance Action Decision
        if rul_lo <= self.emergency_threshold:
            action = "EMERGENCY_SHUTDOWN"
            derate_pct = 100.0
            operational_rpm = 0.0
        elif rul_lo <= self.inspection_threshold:
            action = "SCHEDULE_INSPECTION"
            # Dynamic proportional derating between 5% and 15%
            fraction = (self.inspection_threshold - rul_lo) / (self.inspection_threshold - self.emergency_threshold)
            derate_pct = 5.0 + 10.0 * fraction
            operational_rpm = self.nominal_rpm * (1.0 - derate_pct / 100.0)
        else:
            action = "NORMAL_OPERATION"
            derate_pct = 0.0
            operational_rpm = self.nominal_rpm

        # 2. Physics-Based Life Extension Calculation
        # Paris-Erdogan law: da/dt proportional to (sigma * sqrt(a))^m (m ~ 3.2).
        # Reducing RPM by derate_pct reduces dynamic stress by ~ 0.8 * derate_pct,
        # yielding extended remaining life:
        if derate_pct > 0.0 and derate_pct < 100.0:
            stress_reduction = (1.0 - 0.008 * derate_pct)
            life_extension_factor = 1.0 / (stress_reduction ** 3.2)
            extended_rul = rul_lo * life_extension_factor
            life_gain_pct = (life_extension_factor - 1.0) * 100.0
        else:
            extended_rul = rul_lo
            life_gain_pct = 0.0

        # 3. Expected Economic Cost Calculation
        p_failure = max(0.001, min(0.999, np.exp(-rul_lo / 6.0)))
        expected_cost = (
            self.c_preventive * (1 if action == "SCHEDULE_INSPECTION" else 0)
            + self.c_catastrophic * p_failure
            + self.c_derate_per_pct * derate_pct * 10.0
        )

        return {
            "action": action,
            "derate_pct": round(derate_pct, 2),
            "operational_rpm": round(operational_rpm, 1),
            "original_lower_rul": round(rul_lo, 1),
            "extended_lower_rul": round(extended_rul, 1),
            "life_extension_pct": round(life_gain_pct, 1),
            "expected_lifecycle_cost_usd": round(expected_cost, 2)
        }
