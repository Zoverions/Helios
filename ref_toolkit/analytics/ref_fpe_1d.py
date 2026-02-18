"""Stable 1D Fokker-Planck solver and plotting for REF."""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from ..utils import normalize_pdf, safe_log
from typing import Tuple, Dict, Any


def fpe_rhs_stable(t: float, P: np.ndarray, phi_grid: np.ndarray, omega: float, g_rel: float, gamma: float, sigma: float) -> np.ndarray:
    dphi = phi_grid[1] - phi_grid[0]
    safe_phi = np.maximum(phi_grid, 1e-9)
    # drift
    mu = -(omega**2 - g_rel) * safe_phi - gamma * (safe_log(safe_phi) + 1.0)
    # clip mu to prevent runaway terms in stiff regions
    mu = np.clip(mu, -1e6, 1e6)
    # diffusion
    D = (sigma * safe_phi)**2

    # Conservative upwind flux scheme (robust to singularity)
    J = np.zeros_like(phi_grid)
    # advective flux (upwind)
    adv_flux = np.zeros_like(phi_grid)
    adv_flux[1:] = np.where(mu[:-1] > 0, mu[:-1] * P[:-1], mu[1:] * P[1:])
    # diffusive flux (central-like difference but conservative)
    diff_flux = np.zeros_like(phi_grid)
    DP = D * P
    diff_flux[1:] = (DP[1:] - DP[:-1]) / dphi
    J = adv_flux - diff_flux

    # divergence of flux -> dP/dt
    dPdt = np.zeros_like(P)
    dPdt[1:-1] = -(J[2:] - J[1:-1]) / dphi
    # zero-flux boundary conditions (conservative)
    dPdt[0] = 0.0
    dPdt[-1] = 0.0
    return dPdt


def solve_fpe(phi_grid: np.ndarray, P0: np.ndarray, omega: float, g_rel: float, gamma: float, sigma: float, t_span: Tuple[float, float] = (0, 20)) -> np.ndarray:
    if sigma <= 1e-9:
        raise RuntimeError(f"Sigma too small or zero: {sigma}")
    sol = solve_ivp(
        fun=lambda t, y: fpe_rhs_stable(t, y, phi_grid, omega, g_rel, gamma, sigma),
        t_span=t_span,
        y0=P0,
        method='BDF',
        atol=1e-9,
        rtol=1e-6,
    )
    if not sol.success:
        raise RuntimeError('FPE solver failed: ' + sol.message)
    P_final = sol.y[:, -1]
    # ensure positivity and normalize
    P_final = np.clip(P_final, 0.0, None)
    P_final = normalize_pdf(P_final, phi_grid)
    return P_final


def compute_stats(phi_grid: np.ndarray, P: np.ndarray) -> Tuple[float, float]:
    mean = np.trapezoid(phi_grid * P, phi_grid)
    var = np.trapezoid(P * (phi_grid - mean)**2, phi_grid)
    std = np.sqrt(var)
    return mean, std


def run_fpe_analysis(
    out_file: str = 'fpe_evolution.png',
    mode: str = 'demo',
    omega: float = None,
    g_rel: float = None,
    gamma: float = None,
    sigma: float = None
) -> Dict[str, Any]:
    phi_grid = np.linspace(0.01, 2.0, 200)
    P0 = np.exp(-((phi_grid - 1.0)**2) / (2 * 0.1**2))
    P0 /= np.trapezoid(P0, phi_grid)

    # Defaults
    omega_def, g_rel_def, gamma_def, sigma_def = 1.0, 0.5, 0.1, 0.02

    if mode == 'uniform':
        g_rel_def = 0.0

    # Override defaults if provided
    omega_val = omega if omega is not None else omega_def
    g_rel_val = g_rel if g_rel is not None else g_rel_def
    gamma_val = gamma if gamma is not None else gamma_def
    sigma_val = sigma if sigma is not None else sigma_def

    P_final = solve_fpe(phi_grid, P0, omega_val, g_rel_val, gamma_val, sigma_val)
    mean, std = compute_stats(phi_grid, P_final)

    # If demo, also compute uniform for comparison
    if mode == 'demo':
        # Use computed values
        P_uni = solve_fpe(phi_grid, P0, 1.0, 0.0, gamma_val, sigma_val)
        mean_u, std_u = compute_stats(phi_grid, P_uni)

    plt.figure(figsize=(8, 6))
    plt.plot(phi_grid, P_final, label=f'Hierarchical (σ={std:.3f})')
    if mode == 'demo':
        plt.plot(phi_grid, P_uni, linestyle='--', label=f'Uniform (σ={std_u:.3f})')
    plt.xlabel('Order Parameter (φ)')
    plt.ylabel('Probability Density P(φ)')
    plt.legend(); plt.grid(True); plt.title('FPE: Stationary Distributions')
    plt.savefig(out_file, dpi=300)
    plt.close()

    return {'phi': phi_grid, 'P': P_final, 'mean': mean, 'std': std}