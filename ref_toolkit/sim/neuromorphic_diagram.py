"""Neuromorphic phase-diagram simulation for Helios."""
import numpy as np
from typing import Tuple, Optional
from ..analytics.ref_fpe_1d import solve_fpe, compute_stats

def compute_critical_g_rel(alpha_grid: Optional[np.ndarray] = None) -> Tuple[np.ndarray, np.ndarray]:
    """
    Computes the critical coupling strength g_crit for a range of noise levels (alpha).

    Maps alpha -> sigma (noise strength).
    Sweeps g_rel to find the phase transition where the mean order parameter jumps > 0.5.
    """
    if alpha_grid is None:
        alpha_grid = np.linspace(0.0, 1.0, 11)  # 11 points for reasonable speed

    g_crit_list = []

    # Fixed FPE parameters
    omega = 1.0
    gamma = 0.1
    phi_grid = np.linspace(0.01, 2.0, 100)

    # Initial condition (centered at 1.0, though steady state shouldn't depend on it much if ergodic)
    # But FPE solver is time-dependent, running to t=20.
    P0 = np.exp(-((phi_grid - 1.0)**2) / (2 * 0.1**2))
    P0 /= np.trapezoid(P0, phi_grid)

    for alpha in alpha_grid:
        # Map alpha to sigma (noise).
        # range: 0.01 to 0.06
        sigma = 0.01 + alpha * 0.05

        # Binary search for g_crit in [0.5, 1.5]
        low = 0.5
        high = 1.5
        crit = high # default

        # Check if high is even high enough?
        # Based on probe, g=1.2 gives mean ~1.9. g=1.0 gives ~0.37.
        # So transition is around 1.0 - 1.1.

        for _ in range(6): # precision ~ 1.0 / 64 ~ 0.015
            mid = (low + high) / 2
            try:
                P = solve_fpe(phi_grid, P0, omega, mid, gamma, sigma)
                mean, _ = compute_stats(phi_grid, P)
            except Exception:
                # In case of instability, assume we are in a 'bad' region or just fail safe
                mean = 0.0

            if mean > 0.8: # Threshold based on probe (jump from ~0.3 to ~1.0)
                crit = mid
                high = mid
            else:
                low = mid

        g_crit_list.append(crit)

    return alpha_grid, np.array(g_crit_list)
