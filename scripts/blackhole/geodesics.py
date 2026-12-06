"""Null geodesics around a Schwarzschild black hole, and the sky -> viewBox map
used by the hero artwork.

Units: M = 1, camera at r = infinity.  The orbit of a photon is planar, so with
u = 1/r along the orbital plane each ray obeys

    u'' + u = 3 M u^2            (primes: derivative wrt the orbital azimuth)

which is integrated with RK4 for every pixel of the image plane.  The image
plane is parametrised by the impact parameter (alpha, beta): beta runs along the
projection of the disk normal, alpha perpendicular to it.  A ray crossing the
equatorial plane at radius r comes from the disk at radius r, so the level set
r = const in the image plane is exactly the image of a circular orbit.

The first two crossings that land on the emitting annulus are recorded, with
the frequency shift g = sqrt(1 - 2M/r) / (gamma (1 - beta . n)) of gas moving on
the circular orbit there: the first crossing is the direct image, the second is
the ray that went round behind the hole (the photon ring and, for b just above
3*sqrt(3) M, the images that keep going round).  Rays captured by the hole
(b < 3*sqrt(3) M) never cross, and their g is NaN.
"""
import numpy as np

M = 1.0
BC = 3.0 * np.sqrt(3.0) * M          # critical impact parameter = shadow radius

# viewBox mapping: 16.55 px per M puts the shadow at r = 86 px, the value the
# artwork has always used, centred on (360, 305) of the 640x330 viewBox.
S = 16.55
CX, CY = 360.0, 305.0
THETA = np.deg2rad(-13.0)            # camera roll, keeps the old composition


def trace(i_deg=76.0, rin=6.0, rout=26.0, W=1300, H=800, half=30.0,
          psi_max=4.0 * np.pi, dpsi=0.002):
    """Crossing radius r(alpha, beta) of the disk image (NaN where there is none)."""
    i = np.deg2rad(i_deg)
    px = 2.0 * half / W
    alpha = (np.arange(W) + 0.5) * px - half
    beta = (0.5 * H - (np.arange(H) + 0.5)) * px
    A, B = np.meshgrid(alpha, beta)

    n = np.array([np.sin(i), 0.0, np.cos(i)])
    bvec = (A[..., None] * np.array([0.0, 1.0, 0.0])
            + B[..., None] * np.array([-np.cos(i), 0.0, np.sin(i)]))
    b = np.linalg.norm(bvec, axis=-1)
    bb = bvec / (b[..., None] + 1e-30)

    # azimuth (in the orbital plane) at which the ray first crosses the disk
    psi_eq = np.mod(np.arctan2(-b * np.cos(i), B * np.sin(i)), np.pi)

    shape = A.shape
    u = np.zeros(shape)
    up = 1.0 / np.maximum(b, 1e-6)
    got = np.zeros(shape, bool)
    got2 = np.zeros(shape, bool)
    skipped = np.zeros(shape, bool)   # crossed the hole in the disk (r < rin)
    dead = np.zeros(shape, bool)
    r_img = np.full(shape, np.nan)
    r_img2 = np.full(shape, np.nan)
    g1 = np.full(shape, np.nan)
    g2 = np.full(shape, np.nan)
    psi_t = psi_eq.copy()

    zhat = np.array([0.0, 0.0, 1.0])

    def shift(rr, psi_c, uu, upp):
        """g = sqrt(1-2M/r) / (gamma (1 - beta.n)) for gas on that circular orbit"""
        c, sn = np.cos(psi_c), np.sin(psi_c)
        pos = (np.cos(psi_c)[..., None] * n + sn[..., None] * bb) / uu[..., None]
        ke = np.linalg.norm(pos, axis=-1) + 1e-30
        phat = pos / ke[..., None]
        # d/dpsi of (1/u)(cos psi e1 + sin psi e2), e1 = n, e2 = bhat
        tanv = ((-np.sin(psi_c))[..., None] * n + c[..., None] * bb)
        rad = (np.cos(psi_c)[..., None] * n + sn[..., None] * bb)
        dpd = -(upp / uu ** 2)[..., None] * rad + (1.0 / uu)[..., None] * tanv
        n_obs = -dpd / (np.linalg.norm(dpd, axis=-1)[..., None] + 1e-30)
        vhat = np.cross(np.broadcast_to(zhat, phat.shape), phat)
        beta = np.sqrt(np.clip(M / np.maximum(rr - 2.0 * M, 1e-6), 0.0, 0.96))
        gam = 1.0 / np.sqrt(1.0 - beta ** 2)
        dop = 1.0 / (gam * (1.0 - beta * np.sum(vhat * n_obs, axis=-1)))
        return np.sqrt(np.clip(1.0 - 2.0 * M / np.maximum(rr, 1e-6), 0.0, 1.0)) * dop

    def f(uu):
        uu = np.clip(uu, 0.0, 4.0)
        return 3.0 * M * uu ** 2 - uu

    psi = 0.0
    for _ in range(int(psi_max / dpsi) + 2):
        u0, v0 = u, up
        k1u, k1v = v0, f(u0)
        k2u = v0 + 0.5 * dpsi * k1v
        k2v = f(u0 + 0.5 * dpsi * k1u)
        k3u = v0 + 0.5 * dpsi * k2v
        k3v = f(u0 + 0.5 * dpsi * k2u)
        k4u = v0 + dpsi * k3v
        k4v = f(u0 + dpsi * k3u)
        u = u0 + dpsi / 6.0 * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        up = v0 + dpsi / 6.0 * (k1v + 2.0 * k2v + 2.0 * k3v + k4v)
        psi += dpsi
        u = np.clip(u, -1e3, 1e3)
        # u > 0.5 is inside the horizon, u < 0 is a ray that escaped
        dead |= (((u > 0.5) | (u < 0.0)) & ~got)

        hit = (psi >= psi_t) & ~dead & ~got2
        if hit.any():
            frac = (psi_t - (psi - dpsi)) / dpsi
            uu = u0 + frac * (u - u0)
            rr = 1.0 / np.maximum(uu, 1e-9)
            ok = hit & (rr > rin) & (rr < rout)
            take2 = ok & skipped & ~got2
            ok1 = ok & ~skipped & ~got
            if ok1.any():
                r_img = np.where(ok1, rr, r_img)
                g1 = np.where(ok1, shift(rr, psi_t, uu, v0), g1)
            if take2.any():
                r_img2 = np.where(take2, rr, r_img2)
                g2 = np.where(take2, shift(rr, psi_t, uu, v0), g2)
            got |= ok1
            got2 |= take2
            # a crossing outside the disk ends the ray; one inside its hole does
            # not -- that ray may come back round and cross the disk again
            dead |= hit & (rr >= rout)
            skipped |= hit & (rr <= rin)
            psi_t = np.where(hit, psi_t + np.pi, psi_t)
        if (dead | got | (skipped & got2)).all():
            break

    return dict(alpha=alpha, beta=beta, r=r_img, r2=r_img2, g1=g1, g2=g2, px=px)


def level_paths(field, x, y, level, min_len=8):
    """closed iso-level polylines of `field` (NaN = no crossing)"""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f = np.ma.masked_invalid(field)
    fig = plt.figure()
    ax = fig.add_subplot(111)
    cs = ax.contour(x, y, f, levels=[level])
    paths = [seg for seg in cs.allsegs[0] if len(seg) >= min_len]
    plt.close(fig)
    return paths


def to_view(p):
    """sky (alpha, beta) -> viewBox pixels, with the cosmetic roll applied"""
    a, b = p[:, 0], p[:, 1]
    x = CX + S * (a * np.cos(THETA) + b * np.sin(THETA))
    y = CY - S * (-a * np.sin(THETA) + b * np.cos(THETA))
    return np.stack([x, y], -1)


def resample(pts, n):
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    if s[-1] <= 0:
        return pts
    t = np.linspace(0.0, s[-1], n)
    return np.stack([np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])], -1)


def spline(pts):
    """open Catmull-Rom through pts -> cubic bezier commands (no leading M)"""
    p = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    d = ""
    for k in range(1, len(pts)):
        p0, p1, p2, p3 = p[k - 1], p[k], p[k + 1], p[k + 2]
        c1 = p1 + (p2 - p0) / 6.0
        c2 = p2 - (p3 - p1) / 6.0
        d += "C%.1f %.1f %.1f %.1f %.1f %.1f" % (c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    return d


def curve(pts, per=40.0, nmin=6, nmax=40):
    """resample to roughly one point per `per` px, then fit"""
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    n = int(np.clip(seg.sum() / per, nmin, nmax))
    return resample(pts, n)


def ring_images(alpha, beta, i_deg=76.0, rin=6.0, rout=24.8,
                psi_max=8.0 * np.pi, dpsi=0.003):
    """Light that has already gone round the hole at least once.

    For every impact parameter in (alpha, beta) integrate the ray and add up the
    emission of each equatorial crossing *after the first one*: that is the
    secondary image, the tertiary image, and so on, which all pile up against
    b = 3 sqrt(3) M.  Returns the summed surface brightness.
    """
    i = np.deg2rad(i_deg)
    A = np.asarray(alpha, dtype=float)
    B = np.asarray(beta, dtype=float)
    shape = A.shape

    n = np.array([np.sin(i), 0.0, np.cos(i)])
    bvec = (A[..., None] * np.array([0.0, 1.0, 0.0])
            + B[..., None] * np.array([-np.cos(i), 0.0, np.sin(i)]))
    b = np.linalg.norm(bvec, axis=-1)
    bb = bvec / (b[..., None] + 1e-30)
    psi_eq = np.mod(np.arctan2(-b * np.cos(i), B * np.sin(i)), np.pi)

    u = np.zeros(shape)
    up = 1.0 / np.maximum(b, 1e-9)
    acc = np.zeros(shape)
    k = np.zeros(shape, int)              # crossings so far
    dead = np.zeros(shape, bool)
    psi_t = psi_eq.copy()
    zhat = np.array([0.0, 0.0, 1.0])

    def shift(rr, psi_c, uu, upp):
        c, sn = np.cos(psi_c), np.sin(psi_c)
        pos = (c[..., None] * n + sn[..., None] * bb) / np.maximum(uu, 1e-9)[..., None]
        phat = pos / (np.linalg.norm(pos, axis=-1) + 1e-30)[..., None]
        tanv = ((-np.sin(psi_c))[..., None] * n + c[..., None] * bb)
        rad = (c[..., None] * n + sn[..., None] * bb)
        dpd = -(upp / np.maximum(uu, 1e-9) ** 2)[..., None] * rad + (1.0 / np.maximum(uu, 1e-9))[..., None] * tanv
        n_obs = -dpd / (np.linalg.norm(dpd, axis=-1) + 1e-30)[..., None]
        vhat = np.cross(np.broadcast_to(zhat, phat.shape), phat)
        v = np.sqrt(np.clip(M / np.maximum(rr - 2.0 * M, 1e-6), 0.0, 0.96))
        gam = 1.0 / np.sqrt(1.0 - v ** 2)
        dop = 1.0 / (gam * (1.0 - v * np.sum(vhat * n_obs, axis=-1)))
        return np.sqrt(np.clip(1.0 - 2.0 * M / np.maximum(rr, 1e-6), 0.0, 1.0)) * dop

    def f(uu):
        return 3.0 * M * np.clip(uu, 0.0, 4.0) ** 2 - np.clip(uu, 0.0, 4.0)

    psi = 0.0
    for _ in range(int(psi_max / dpsi) + 2):
        u0, v0 = u, up
        k1u, k1v = v0, f(u0)
        k2u = v0 + 0.5 * dpsi * k1v
        k2v = f(u0 + 0.5 * dpsi * k1u)
        k3u = v0 + 0.5 * dpsi * k2v
        k3v = f(u0 + 0.5 * dpsi * k2u)
        k4u = v0 + dpsi * k3v
        k4v = f(u0 + dpsi * k3u)
        u = np.clip(u0 + dpsi / 6.0 * (k1u + 2.0 * k2u + 2.0 * k3u + k4u), -1e3, 1e3)
        up = v0 + dpsi / 6.0 * (k1v + 2.0 * k2v + 2.0 * k3v + k4v)
        psi += dpsi
        dead |= ((u > 0.5) | (u < 0.0))

        hit = (psi >= psi_t) & ~dead
        if hit.any():
            frac = (psi_t - (psi - dpsi)) / dpsi
            uu = u0 + frac * (u - u0)
            rr = 1.0 / np.maximum(uu, 1e-9)
            keep = hit & (k >= 1) & (rr > rin) & (rr < rout)
            if keep.any():
                e = (rr / rin) ** -2.4
                g = shift(rr, psi_t, uu, v0)
                acc = np.where(keep, acc + e * np.clip(g, 0.0, 3.0) ** 3, acc)
            psi_t = np.where(hit, psi_t + np.pi, psi_t)
            k = np.where(hit, k + 1, k)
        if dead.all():
            break

    return acc
