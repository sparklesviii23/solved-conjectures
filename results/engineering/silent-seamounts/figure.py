"""Figure: the silent seamount of case 4 next to a plain one, with the vertical motion of the water at one moment of a straight tide."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.interpolate import CubicSpline
from scipy.special import hankel1, jv
from march import cheb
from radiate import outgoing
T = np.loadtxt('seabed_4.csv', delimiter=','); H, F, r1 = 3., .5, 22.; km = 36.6 / H; zk = 4.5 / H           # M2 tide, N = 1e-3 /s, latitude 29 degrees, ocean depth 4.5 km
ra, rb = T[0, 0], T[-1, 0]; out = {}; phase = np.exp(-1j * 0.)
for name, col in (('silent', 1), ('plain', 3)):
    sp = CubicSpline(T[:, 0], T[:, col]); st = 12000; x = np.linspace(ra, rb, 2 * st + 1); rec = []; nin = 10; n = 32; nm = 16
    res = outgoing(sp(x), sp(x, 1), ra, rb, F, H, n=n, nin=nin, nm=nm, record=(60, rec)); z = cheb(n)[1]; cc = [res[0][2], res[1][2]]; m = nin + 1
    R = np.array([q[0] for q in rec]); D = np.array([q[1][0] for q in rec]); W = np.array([cc[0] @ q[4][:m] + cc[1] @ q[4][m:] for q in rec])               # flank: sum of both circular tides, section theta = 0
    ro = np.linspace(rb, r1, 300); K = np.arange(1, nm + 1) * np.pi / H; Wo = sum((res[i][0] * hankel1(1, np.outer(ro, K))) @ (K[:, None] * np.sin(np.pi * np.outer(np.arange(1, nm + 1), z))) for i in (0, 1))
    ri = np.linspace(0, ra, 20); k = np.arange(1, nin + 1) * np.pi; sc = 1 / np.maximum(np.abs(jv(1, k * ra)), .1); Wi = sum((cc[i][1:] * sc * jv(1, np.outer(ri, k))) @ (k[:, None] * np.sin(np.pi * np.outer(np.arange(1, nin + 1), z))) for i in (0, 1))
    out[name] = np.r_[ri, R, ro], np.r_[np.ones(20), D, np.full(300, H)], (np.vstack([Wi, W, Wo]) * phase).real, z
    print('%s seamount: power of the internal tide %.2e (s = +1) %.2e (s = -1)' % (name, res[0][1], res[1][1]))
cm = LinearSegmentedColormap.from_list('d', ['#184f95', '#6da7ec', '#f0efec', '#f0986d', '#a8361c']); ink = '#33322e'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#8a8984', 'text.color': ink, 'axes.labelcolor': ink, 'xtick.color': ink, 'ytick.color': ink})
top = np.quantile(np.abs(out['plain'][2]), .985); fig, ax = plt.subplots(2, 1, figsize=(8.2, 5.4), sharex=True, constrained_layout=True)
for a, (name, title) in zip(ax, (('plain', 'Ordinary seamount: the internal tide runs away on all sides'), ('silent', 'Silent seamount, same height and width: motion only above the flank'))):
    R, D, W, z = out[name]; X = np.repeat(R[:, None], len(z), 1) * km; Y = -np.outer(D, z) * zk
    for sg in (1, -1): im = a.pcolormesh(sg * X, Y, sg * W / top, cmap=cm, vmin=-1, vmax=1, shading='gouraud', rasterized=True)
    xx = np.r_[-R[::-1], R] * km; yy = -np.r_[D[::-1], D] * zk; a.fill_between(xx, yy, -5, color='#b9b2a3', lw=0); a.plot(xx, yy, color='#6b6558', lw=1.2)
    a.set_ylim(-4.95, 0); a.set_xlim(-r1 * km, r1 * km); a.set_ylabel('depth (km)'); a.set_yticks([0, -1, -2, -3, -4], ['0', '1', '2', '3', '4']); a.set_title(title, fontsize=10, loc='left')
ax[1].set_xlabel('distance from the centre (km)'); cb = fig.colorbar(im, ax=ax, shrink=.7, ticks=[-1, 0, 1]); cb.set_label('vertical velocity (relative)'); cb.ax.set_yticklabels(['down', '0', 'up'])
fig.savefig('silent_seamount.png', dpi=170)
