"""Full radiation problem: uniform tide at infinity, regular field over the flat top (all inner modes allowed), outgoing internal waves outside."""
import numpy as np
from scipy.special import jv, jvp, hankel1, hankel2, h1vp, h2vp
from march import march, modes, cheb


def outgoing(dep, sl, r0, r1, F, H, h=1., n=40, nin=10, nm=16, record=None):
    """dep, sl: seabed depth and slope on 2*steps+1 points between r0 and r1 (flat inside r0 and outside r1).
    Returns for s = +1, -1: outgoing mode amplitudes, power (both per unit tide gradient), and the inner coefficients."""
    st = (len(dep) - 1) // 2; z = cheb(n)[1]; j = np.arange(1, nin + 1); k = j * np.pi / h; sc = 1 / np.maximum(np.abs(jv(1, k * r0)), .1)
    P0 = np.vstack([np.full((1, n + 1), r0), (sc * jv(1, k * r0))[:, None] * np.cos(np.pi * np.outer(j, z))]); A0 = np.vstack([np.ones((1, n + 1)), (sc * k * jvp(1, k * r0))[:, None] * np.cos(np.pi * np.outer(j, z))])
    B0 = np.vstack([np.zeros((1, n + 1)), (sc * k * jv(1, k * r0))[:, None] * np.sin(np.pi * np.outer(j, z))]); m = nin + 1; two = lambda u: np.vstack([u, u])
    s = np.r_[np.ones(m), -np.ones(m)]; bed = np.repeat(dep[:, None], 2 * m, 1), np.repeat(sl[:, None], 2 * m, 1)
    P, A, B, z = march(bed, r0, r1, s, F, n, st, init=(two(P0), two(A0), two(B0)), record=record); a, da = modes(P, A, z, nm); K = np.arange(1, nm + 1) * np.pi / H; res = []
    for i, sg in ((0, 1), (m, -1)):
        aa, dd = a[i:i + m], da[i:i + m]; det = hankel1(1, K * r1) * K * h2vp(1, K * r1) - hankel2(1, K * r1) * K * h1vp(1, K * r1)
        out = (aa[:, 1:] * K * h2vp(1, K * r1) - dd[:, 1:] * hankel2(1, K * r1)) / det; inc = (dd[:, 1:] * hankel1(1, K * r1) - aa[:, 1:] * K * h1vp(1, K * r1)) / det
        q = np.linalg.solve(inc[1:, :nin].T, -inc[0, :nin]); c = np.r_[1, q]; c1 = ((aa[:, 0] / r1 + dd[:, 0]) / 2) @ c; amp = (c @ out) / c1
        res.append((amp, (np.abs(amp) ** 2).sum(), c / c1, np.abs((c @ inc) / c1).max()))      # power ~ sum over modes of |amplitude|^2 (flux per mode ~ k_n * |a|^2/(k_n r))
    return res
