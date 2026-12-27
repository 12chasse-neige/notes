#!/usr/bin/env python3
"""Numerical integration and Fisher-matrix calculation for Homework 4, Problem 2."""

import numpy as np
from scipy.integrate import quad

GM_SUN_C3 = 4.92549e-6  # s
MPC_C = 1.02927e14      # s

M1 = 1.3
M2 = 1.3
M_TOT = M1 + M2
ETA = M1 * M2 / M_TOT**2
MC_MSUN = M_TOT * ETA**(3.0 / 5.0)
MC_SEC = MC_MSUN * GM_SUN_C3

D_MPC = 30.0
D_SEC = D_MPC * MPC_C

# iota = pi/2, F+ = 1, Fx = 0 => q+ = 1/2
A0 = np.sqrt(5.0 / 24.0) * np.pi**(-2.0 / 3.0) * MC_SEC**(5.0 / 6.0) / D_SEC
A_DET = 0.5 * A0


def noise_psd(f):
    x = f / 245.4
    return 1.0e-48 * (
        0.0152 * x**(-4.0)
        + 0.2935 * x**(-9.0 / 4.0)
        + 2.7951 * x**(3.0 / 2.0)
        - 6.508 * x**(3.0 / 4.0)
        + 17.7622
    )


def weight_integrand(f):
    return 4.0 * A_DET**2 * f**(-7.0 / 3.0) / noise_psd(f)


def deriv_factors(f):
    """Return (1/h) * dh/dlambda for (ln Mc, ln D, tc, phi_c)."""
    u = (np.pi * MC_SEC * f)**(-5.0 / 3.0)
    return np.array([
        5.0 / 6.0 - 1j * (5.0 / 128.0) * u,
        -1.0 + 0j,
        1j * 2.0 * np.pi * f,
        -1j,
    ])


def fisher_quad(fmin, fmax, epsrel=1e-12):
    gamma = np.zeros((4, 4))
    for i in range(4):
        for j in range(i, 4):
            def integrand(f):
                fac = deriv_factors(f)
                return weight_integrand(f) * np.real(np.conj(fac[i]) * fac[j])
            val, _ = quad(integrand, fmin, fmax, epsrel=epsrel, epsabs=0.0, limit=200)
            gamma[i, j] = gamma[j, i] = val
    return gamma


def fisher_trapz(fmin, fmax, n_pts):
    fs = np.linspace(fmin, fmax, n_pts)
    w = weight_integrand(fs)
    u = (np.pi * MC_SEC * fs)**(-5.0 / 3.0)
    facs = np.vstack([
        5.0 / 6.0 - 1j * (5.0 / 128.0) * u,
        -np.ones_like(fs),
        1j * 2.0 * np.pi * fs,
        -1j * np.ones_like(fs),
    ])
    gamma = np.zeros((4, 4))
    for i in range(4):
        for j in range(i, 4):
            gamma[i, j] = gamma[j, i] = np.trapezoid(
                w * np.real(np.conj(facs[i]) * facs[j]), fs
            )
    return gamma


def main():
    h100 = A_DET * 100.0**(-7.0 / 6.0)
    print(f"Mc = {MC_MSUN:.8f} M_sun")
    print(f"G*Mc/c^3 = {MC_SEC:.6e} s, D/c = {D_SEC:.6e} s")
    print(f"A_det = {A_DET:.6e} s^(-1/6), |h_det(100 Hz)| = {h100:.6e} Hz^-1")

    rho2_tot, _ = quad(weight_integrand, 20.0, 1000.0, epsrel=1e-12, epsabs=0.0)
    rho2_low, _ = quad(weight_integrand, 20.0, 150.0, epsrel=1e-12, epsabs=0.0)
    rho_opt = np.sqrt(rho2_tot)
    r_val = rho2_low / rho2_tot

    num_x, _ = quad(
        lambda f: weight_integrand(f) / (4.0 if f < 150.0 else 1.0),
        20.0, 1000.0, points=[150.0], epsrel=1e-12, epsabs=0.0,
    )
    var_x, _ = quad(
        lambda f: weight_integrand(f) / (16.0 if f < 150.0 else 1.0),
        20.0, 1000.0, points=[150.0], epsrel=1e-12, epsabs=0.0,
    )
    rho_x = num_x / np.sqrt(var_x)
    print(f"\n(b) rho_opt = {rho_opt:.6f}, r = {r_val:.6f}, rho_X = {rho_x:.6f}, "
          f"rho_X/rho_opt = {rho_x/rho_opt:.6f}, loss = {1.0 - rho_x/rho_opt:.6f}")

    # Amplitude vs phase contribution to Gamma_11
    g11_amp, _ = quad(lambda f: weight_integrand(f) * (5.0 / 6.0)**2, 20.0, 1000.0, epsrel=1e-12)
    g11_ph, _ = quad(
        lambda f: weight_integrand(f) * ((5.0 / 128.0) * (np.pi * MC_SEC * f)**(-5.0 / 3.0))**2,
        20.0, 1000.0, epsrel=1e-12,
    )
    print(f"G11 amp = {g11_amp:.4f}, phase = {g11_ph:.6e}, ratio = {g11_ph/g11_amp:.3e}")

    g20 = fisher_quad(20.0, 1000.0)
    g40 = fisher_quad(40.0, 1000.0)
    c2_20 = np.linalg.inv(g20[:2, :2])
    c4_20 = np.linalg.inv(g20)
    c4_40 = np.linalg.inv(g40)

    print("\n(c) 2D Fisher [20, 1000] Hz:")
    print(g20[:2, :2])
    print("Inverse:")
    print(c2_20)
    print(f"sigma_Mc/Mc = {np.sqrt(c2_20[0,0]):.6e}, sigma_D/D = {np.sqrt(c2_20[1,1]):.6e}")

    print("\n(d) 4D Fisher [20, 1000] Hz:")
    print(g20)
    print(f"sigma_Mc/Mc = {np.sqrt(c4_20[0,0]):.6e}, sigma_D/D = {np.sqrt(c4_20[1,1]):.6e}, "
          f"sigma_tc = {np.sqrt(c4_20[2,2]):.6e} s, sigma_phic = {np.sqrt(c4_20[3,3]):.6e} rad")

    rho40 = np.sqrt(g40[1, 1])
    print(f"\n(d) [40, 1000] Hz: rho_opt = {rho40:.6f}, "
          f"sigma_Mc/Mc = {np.sqrt(c4_40[0,0]):.6e}, sigma_D/D = {np.sqrt(c4_40[1,1]):.6e}")
    print(f"Ratios (40/20): rho = {rho40/rho_opt:.6f}, "
          f"sigma_Mc/Mc = {np.sqrt(c4_40[0,0])/np.sqrt(c4_20[0,0]):.6f}")
    raw20 = 1.0 / np.sqrt(g20[0, 0])
    raw40 = 1.0 / np.sqrt(g40[0, 0])
    deg20 = np.sqrt(c4_20[0, 0]) / raw20
    deg40 = np.sqrt(c4_40[0, 0]) / raw40
    print(f"G11 drop = {g20[0,0]/g40[0,0]:.4f}x, raw 1/sqrt(G11) ratio = {raw40/raw20:.4f}x, "
          f"degeneracy factor {deg20:.4f} -> {deg40:.4f} ({deg40/deg20:.4f}x)")

    print("\nConvergence check (uniform trapezoid vs quad):")
    for fmin in (20.0, 40.0):
        print(f"  Band [{fmin:.0f}, 1000] Hz:")
        for n_pts in (2000, 10000, 50000):
            g = fisher_trapz(fmin, 1000.0, n_pts)
            c2 = np.linalg.inv(g[:2, :2])
            c4 = np.linalg.inv(g)
            print(f"    N={n_pts:5d}: rho={np.sqrt(g[1,1]):.6f}, "
                  f"2D=({np.sqrt(c2[0,0]):.6e}, {np.sqrt(c2[1,1]):.6e}), "
                  f"4D=({np.sqrt(c4[0,0]):.6e}, {np.sqrt(c4[1,1]):.6e})")
        g = fisher_quad(fmin, 1000.0)
        c2 = np.linalg.inv(g[:2, :2])
        c4 = np.linalg.inv(g)
        print(f"    quad   : rho={np.sqrt(g[1,1]):.6f}, "
              f"2D=({np.sqrt(c2[0,0]):.6e}, {np.sqrt(c2[1,1]):.6e}), "
              f"4D=({np.sqrt(c4[0,0]):.6e}, {np.sqrt(c4[1,1]):.6e})")


if __name__ == "__main__":
    main()
