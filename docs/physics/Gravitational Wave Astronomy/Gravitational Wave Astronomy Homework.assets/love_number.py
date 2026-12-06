"""Quadrupolar Love numbers for Newtonian polytropes.

Integrate the Lane–Emden background and the Clairaut–Radau equation together:

    D(s) = rho/mean_rho = -s theta^n / (3 theta')
    s y2' + y2^2 - y2 + 6 D(s) (y2 + 1) - 6 = 0

The regular centre has theta(0) = 1, theta'(0) = 0, D(0) = 1,
and y2(0) = y2'(0) = 0. The centre series at a small starting radius s0 is

    D(s)  = 1 + d2 s^2 + d4 s^4 + O(s^6)
    y2(s) = a2 s^2 + b2 s^4 + O(s^6)
    d2 = -n/15,  d4 = n (19n - 25)/3150
    a2 = -6 d2/7,  b2 = -(a2^2 + 6 d2 a2 + 6 d4)/9

DOP853 terminates at the first downward zero of theta, the stellar surface s1.
The surface value gives k2 = (3 - y2(s1)) / (2 (2 + y2(s1))).

Running the script checks the analytic n = 1 case, prints convergence tables
for n = 3/2 and n = 3, and writes two files next to the script.

    love-number-profiles.png   D and y2 versus r/R = s/s1
    love-number-profile.csv    n, s, r_over_R, D, y2

Run with python love_number.py. Requires NumPy, SciPy, and Matplotlib.
"""

from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

from lane_emden import centre_series as lane_emden_centre_series
from lane_emden import lane_emden_rhs

HERE = Path(__file__).resolve().parent
PNG_PATH = HERE / "love-number-profiles.png"
CSV_PATH = HERE / "love-number-profile.csv"

REFERENCE_S0 = 1e-6
REFERENCE_RTOL = 1e-12
STABILITY_TARGET = 1e-4


def centre_series(n, s):
    """Return D and y2 to fourth order in s, including at the centre."""
    d2 = -n / 15.0
    d4 = n * (19.0 * n - 25.0) / 3150.0
    a2 = -6.0 * d2 / 7.0
    b2 = -(a2**2 + 6.0 * d2 * a2 + 6.0 * d4) / 9.0
    s_squared = s**2
    return 1.0 + s_squared * (d2 + s_squared * d4), s_squared * (a2 + s_squared * b2)


def density_ratio(s, theta, dtheta, n):
    """Return D(s) at positive s, clipping past-surface trial stages."""
    return -s * np.maximum(theta, 0.0)**n / (3.0 * dtheta)


def love_number_rhs(s, state, n):
    """Return derivatives of the joint state [theta, theta', y2]."""
    theta, dtheta, y2 = state
    dtheta, ddtheta = lane_emden_rhs(s, (theta, dtheta), n)
    density = density_ratio(s, theta, dtheta, n)
    # Group D - 1 to avoid subtracting two terms near 6 at the centre.
    dy2 = (6.0 * (1.0 - density) * (1.0 + y2) - y2 * (5.0 + y2)) / s
    return dtheta, ddtheta, dy2


def solve_love_number(n, s0=REFERENCE_S0, rtol=REFERENCE_RTOL, s_max=1e3):
    """Return (s1, y2(s1), k2, solution) for 0 <= n < 5.

    Start at s0 << 1 so the centre series is accurate. Increase s_max
    for polytropes close to n = 5, where the stellar radius grows large.
    """
    if not 0.0 <= n < 5.0:
        raise ValueError("The finite-radius polytrope requires 0 <= n < 5.")
    if not 0.0 < s0 < s_max or not np.isfinite(s_max):
        raise ValueError("Require 0 < s0 < s_max < infinity.")
    if not 0.0 < rtol < 1.0:
        raise ValueError("Require 0 < rtol < 1.")

    theta0, dtheta0 = lane_emden_centre_series(n, s0)
    _, y2_0 = centre_series(n, s0)

    def surface(s, state, n):
        return state[0]

    surface.terminal = True
    surface.direction = -1

    sol = solve_ivp(
        love_number_rhs,
        (s0, s_max),
        (theta0, dtheta0, y2_0),
        args=(n,),
        method="DOP853",
        rtol=rtol,
        atol=rtol * 1e-2,
        events=surface,
        dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(f"Integration failed for n={n:g}. {sol.message}")
    if sol.t_events[0].size == 0:
        raise RuntimeError(f"No surface found for n={n:g} before s={s_max:g}.")

    s1 = float(sol.t_events[0][0])
    y2_surface = float(sol.y_events[0][0, 2])
    k2 = (3.0 - y2_surface) / (2.0 * (2.0 + y2_surface))
    return s1, y2_surface, k2, sol


def profile(n, sol, npts=401):
    """Sample (s, D, y2) from the regular centre to the surface."""
    s = np.linspace(0.0, sol.t[-1], npts)
    near = s <= sol.t[0]
    density = np.empty_like(s)
    y2 = np.empty_like(s)
    density[near], y2[near] = centre_series(n, s[near])
    theta, dtheta, y2_outer = sol.sol(s[~near])
    density[~near] = density_ratio(s[~near], theta, dtheta, n)
    y2[~near] = y2_outer
    density[-1] = float(n == 0)  # The incompressible model has D(s1) = 1 inside.
    return s, density, y2


def convergence_table(n, reference):
    """Print the change in k2 as s0 and rtol are varied independently."""
    print(f"\nConvergence for n = {n:g} (reference s0={REFERENCE_S0:g}, rtol={REFERENCE_RTOL:g})")
    print(f"{'s0':>9} {'rtol':>9} {'s1':>15} {'y2(s1)':>15} {'k2':>15} {'rel. change k2':>15}")
    worst = 0.0
    for s0 in (1e-2, 1e-4, REFERENCE_S0):
        for rtol in (1e-8, 1e-10, REFERENCE_RTOL):
            if (s0, rtol) == (REFERENCE_S0, REFERENCE_RTOL):
                s1, y2_surface, k2, _ = reference
            else:
                s1, y2_surface, k2, _ = solve_love_number(n, s0, rtol)
            change = abs(k2 - reference[2]) / abs(reference[2])
            worst = max(worst, change)
            print(f"{s0:9.0e} {rtol:9.0e} {s1:15.10f} {y2_surface:15.10f} {k2:15.10f} {change:15.2e}")
    status = "PASS" if worst < STABILITY_TARGET else "FAIL"
    print(f"Maximum relative k2 change {worst:.2e} (target < {STABILITY_TARGET:.0e}, {status})")


def save_profiles(profiles):
    """Write the plot and CSV from the same sampled profiles."""
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharex=True, layout="constrained")
    rows = []
    for n, (s, density, y2) in profiles.items():
        radius_fraction = s / s[-1]
        label = rf"$n={n:g}$"
        axes[0].plot(radius_fraction, density, lw=2, label=label)
        axes[1].plot(radius_fraction, y2, lw=2, label=label)
        rows.append(np.column_stack((np.full_like(s, n), s, radius_fraction, density, y2)))

    axes[0].set_ylabel(r"$D(s)=\rho/\bar{\rho}$")
    axes[1].set_ylabel(r"$y_2(s)$")
    for ax in axes:
        ax.set(xlabel=r"$r/R$", xlim=(0, 1))
        ax.grid(alpha=0.3, ls=":")
        ax.legend(frameon=False)
    fig.savefig(PNG_PATH, dpi=200)
    plt.close(fig)

    np.savetxt(CSV_PATH, np.vstack(rows), delimiter=",", header="n,s,r_over_R,D,y2",
               comments="", fmt="%.16g")
    print(f"\nWrote {PNG_PATH}\nWrote {CSV_PATH}")


def main():
    print("Lane–Emden and Clairaut–Radau equations (quadrupole)")
    print("SciPy locates s1 with Brent's method at the first downward crossing")
    print("of theta = 0 on the DOP853 interpolant.")

    s1, _, k2, _ = solve_love_number(1.0)
    exact_k2 = (15.0 - np.pi**2) / (2.0 * np.pi**2)
    print(f"\nn = 1 analytic check: s1 = {s1:.12f}, pi = {np.pi:.12f}")
    print(f"k2 = {k2:.12f}, exact = {exact_k2:.12f}, relative error = {abs(k2 / exact_k2 - 1):.2e}")

    reference_runs = {n: solve_love_number(n) for n in (1.5, 3.0)}
    print(f"\n{'n':>4} {'s1':>15} {'y2(s1)':>15} {'k2':>15}")
    for n, (s1, y2_surface, k2, _) in reference_runs.items():
        print(f"{n:4g} {s1:15.10f} {y2_surface:15.10f} {k2:15.10f}")

    for n, reference in reference_runs.items():
        convergence_table(n, reference)

    save_profiles({n: profile(n, run[3]) for n, run in reference_runs.items()})


if __name__ == "__main__":
    main()
