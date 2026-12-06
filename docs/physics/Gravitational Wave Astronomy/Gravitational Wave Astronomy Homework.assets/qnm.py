"""Gaussian 势垒的拟正常模：psi'' + [w^2 - V(x)] psi = 0，V(x) = exp(-x^2/2)。

分离解 Phi = exp(-i w t) psi(x)，故 x -> +inf 的出射波是 exp(+i w x)，
在有限边界 x = L 上的出射条件是 psi'(L) = i w psi(L)；
偶宇称模在中心满足 psi'(0) = 0，本征值 w 由这两个条件确定。
"""

import csv
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))

V = lambda x: np.exp(-x*x/2)


def _rk4_step(x, psi, dpsi, dx, omega2):
    """从 x 走一步 RK4，返回新的 (psi, dpsi)。方程 psi'' = (V(x) - omega^2) psi。"""
    def rhs(xx, y, dy):
        return dy, (V(xx) - omega2)*y
    k1y, k1d = rhs(x, psi, dpsi)
    k2y, k2d = rhs(x + dx/2, psi + dx/2*k1y, dpsi + dx/2*k1d)
    k3y, k3d = rhs(x + dx/2, psi + dx/2*k2y, dpsi + dx/2*k2d)
    k4y, k4d = rhs(x + dx,   psi + dx*k3y,    dpsi + dx*k3d)
    psi = psi + dx/6*(k1y + 2*k2y + 2*k3y + k4y)
    dpsi = dpsi + dx/6*(k1d + 2*k2d + 2*k3d + k4d)
    return psi, dpsi


def mode_profile(w, L=8.0, h=1e-3):
    """归一化 psi(L)=1，从 x=L 向内积到 0

    返回 (x, psi, dpsi)，三者按 x 升序（0 -> L）
    """
    n = int(round(L/h)); dx = -L/n
    omega2 = w*w
    psi, dpsi = 1.0+0j, 1j*w
    xs = np.empty(n+1)
    ys = np.empty(n+1, dtype=complex)
    ds = np.empty(n+1, dtype=complex)
    for i in range(n+1):
        x = L + i*dx
        xs[i], ys[i], ds[i] = x, psi, dpsi
        if i < n:
            psi, dpsi = _rk4_step(x, psi, dpsi, dx, omega2)
    return xs[::-1].copy(), ys[::-1].copy(), ds[::-1].copy()


def resid(w, L=8.0, h=1e-3, traj=False):
    """归一化 psi(L)=1、出射条件 psi'(L)=i w，返回 x=0 处的残差 psi'(0)/psi(0)。

    偶宇称要求该残差为 0。traj=True 时返回 (残差, x, |psi(x)|)。
    """
    x, psi, dpsi = mode_profile(w, L, h)
    residual = dpsi[0]/psi[0]
    return (residual, x, np.abs(psi)) if traj else residual

def qnm(omega_guess=1-0.3j, tol=1e-13, **kw):
    """
    return (omega, |residual|)
    omega_guess : the initial value of omega
    tol         : stop when |residual| < tol
    residual    : resid(), the even parity needs it to be zero
    """
    omega_prev, omega = omega_guess, omega_guess + 1e-3
    residual_prev, residual = resid(omega_prev, **kw), resid(omega, **kw)
    for _ in range(80):
        if abs(residual) < tol: break
        delta = -residual*(omega - omega_prev)/(residual - residual_prev)
        if abs(delta) > 0.3:
            delta *= 0.3/abs(delta)
        omega_prev, residual_prev = omega, residual
        omega = omega + delta
        residual = resid(omega, **kw)
    return omega, abs(residual)


def convergence_table(Ls=(3.0, 4.0, 5.0, 6.0, 7.0, 8.0), hs=(8e-3, 4e-3, 2e-3, 1e-3, 5e-4),
                      L_fixed=8.0, h_fixed=1e-3, tol=1e-13, ref_L=12.0, ref_h=2.5e-4):
    """打印 (1) 固定 h 扫 L、(2) 固定 L 扫 h 两张收敛表，并返回原始数据。

    参考值取 ref_L / ref_h，用来算相对变化；V(L) = exp(-L^2/2) 一并列出，
    便于核对截断误差是否就是这个量级。
    """
    def solve(guess, **kw):
        return qnm(guess, tol=tol, **kw)

    rows_L, rows_h = [], []

    w_ref, _ = solve(1-0.3j, L=ref_L, h=ref_h)
    print(f"reference: L={ref_L:g}, h={ref_h:g} -> {w_ref.real:.12f}{w_ref.imag:+.12f}i")
    print(f"\n(1) L 扫描，固定 h={h_fixed:g}, tol={tol:g}")
    print(f"{'L':>4} {'Re w':>16} {'Im w':>15} {'|R|':>10} {'d/L_ref':>10} {'e^(-L^2/2)':>12}")
    prev = None
    for L in Ls:
        w, r = solve(1-0.3j if prev is None else prev, L=L, h=h_fixed)
        prev = w
        d = abs(w-w_ref)/abs(w_ref)
        rows_L.append((L, w, r, d))
        print(f"{L:4.0f} {w.real:16.12f} {w.imag:+15.12f} {r:10.1e} {d:10.2e} {np.exp(-L*L/2):12.2e}")

    w_ref2, _ = solve(w_ref, L=L_fixed, h=ref_h)
    print(f"\n(2) h 扫描，固定 L={L_fixed:g}, 参考 h={ref_h:g}")
    print(f"{'h':>8} {'Re w':>16} {'Im w':>15} {'|R|':>10} {'d/h_ref':>10}")
    for h in hs:
        w, r = solve(w_ref2, L=L_fixed, h=h)
        d = abs(w-w_ref2)/abs(w_ref2)
        rows_h.append((h, w, r, d))
        print(f"{h:8.1e} {w.real:16.12f} {w.imag:+15.12f} {r:10.1e} {d:10.2e}")

    print(f"\n(3) 收紧求根容限，固定 L={L_fixed:g}, h={h_fixed:g}")
    for t in (1e-8, 1e-10, 1e-12, 1e-13):
        w, r = qnm(1-0.3j, tol=t, L=L_fixed, h=h_fixed)
        print(f"  tol={t:8.0e} -> {w.real:.12f}{w.imag:+.12f}i  |R|={r:.2e}")
    return rows_L, rows_h


def mode_on_interval(w, L=8.0, h=1e-3, normalize="center"):
    """返回 [-L, L] 上的 (x, psi, |psi|)，已按 normalize 归一化。

    偶宇称模满足 psi(-x) = psi(x)，所以只在 [0, L] 上积分，再镜像到负半轴。
    """
    x, psi, _ = mode_profile(w, L, h)
    amp = np.abs(psi)
    if normalize == "center":
        scale = amp[0]
    elif normalize == "max":
        scale = amp.max()
    elif normalize == "none":
        scale = 1.0
    else:
        raise ValueError(f"normalize 只支持 'center'/'max'/'none'，收到 {normalize!r}")
    psi = psi/scale
    # x[:0:-1] 从 L 倒着取到 x_1，取负后接上原序列，避免重复 x=0
    return (np.concatenate([-x[:0:-1], x]),
            np.concatenate([psi[:0:-1], psi]),
            np.concatenate([np.abs(psi[:0:-1]), np.abs(psi)]))


def save_mode_csv(w, L=8.0, h=1e-3, npts=801, normalize="center",
                  fname="qnm-mode.csv"):
    """把 [-L, L] 上的模写进 CSV，列为 x, psi_re, psi_im, abs_psi。

    数据取自 mode_on_interval，与 plot_mode 画图用的完全是同一份，
    所以 abs_psi 列与图的纵坐标逐点一致，报告的数值可直接引用。
    积分网格是 h 步长的约 16000 点，这里重采样到 npts 点。
    """
    x, psi, amp = mode_on_interval(w, L, h, normalize)
    idx = np.unique(np.linspace(0, len(x)-1, npts).round().astype(int))
    out = os.path.join(HERE, fname)
    with open(out, "w", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["x", "psi_re", "psi_im", "abs_psi"])
        for i in idx:
            writer.writerow([f"{x[i]:.6f}", f"{psi[i].real:.8e}",
                             f"{psi[i].imag:.8e}", f"{amp[i]:.8e}"])
    print(f"saved {out}  ({os.path.getsize(out)} bytes)")
    return out


def plot_mode(w, L=8.0, h=1e-3, normalize="center",
              fname="qnm-mode.png", csv_name="qnm-mode.csv", title=None):
    """画 [-L, L] 上的 |psi(x)|，并把同一份数据写成 CSV。

    normalize="center" : 除以 |psi(0)|，中心取 1，图上直接看出向外增长
    normalize="max"    : 除以 max|psi|，峰值为 1
    normalize="none"   : 保留 psi(L)=1 的原始标度
    csv_name=None      : 只出图、不写 CSV
    """
    x_full, _, amp_full = mode_on_interval(w, L, h, normalize)

    fig, ax = plt.subplots(figsize=(5.0, 3.2))
    ax.plot(x_full, amp_full, lw=1.0, color="k")
    ax.set_xlim(-L, L)
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$|\psi(x)|$" + ("" if normalize == "none" else " (arb. units)"))
    if title:
        ax.set_title(title)
    fig.tight_layout()

    out = os.path.join(HERE, fname)
    fig.savefig(out, dpi=200)
    print(f"saved {out}  ({os.path.getsize(out)} bytes)")

    if csv_name:
        save_mode_csv(w, L=L, h=h, normalize=normalize, fname=csv_name)
    return fig, ax


def main():
    w0 = 1-0.3j
    w, D = qnm(w0)
    print(w, abs(D))

if __name__ == '__main__':
    main()