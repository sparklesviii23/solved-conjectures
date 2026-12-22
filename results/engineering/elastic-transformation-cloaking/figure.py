"""Rotation test for a transformed cloak around an irregular cavity (3D map, plane x3 = 0 shown).
At each point: least energy of a rigid rotation over ALL director fields, for one positive-definite isotropic material."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from verify_tools import material_energy
Ro, small = 2.0, .08
def cavity(u): x, y, z = u; return 1 + .22*(x**3 - 3*x*y**2) + .15*x*z + .12*y
def Xi(X):
    r = np.linalg.norm(X); u = X/r; a = cavity(u); e = small*a; q = (a-e)/(Ro-a)**2     # quadratic along each ray: f(a)=e, f(Ro)=Ro, f'(Ro)=1
    return (r - q*(Ro-r)**2)*u
def grad(X, h=1e-5): return np.array([(Xi(X+h*d)-Xi(X-h*d))/(2*h) for d in np.eye(3)]).T
low, meff = material_energy(seed=3)
n = 181; g = np.linspace(-2.05, 2.05, n); E = np.full((n, n), np.nan); worst = np.inf
for i, y in enumerate(g):
    for j, x in enumerate(g):
        X = np.array([x, y, 0.]); r = np.linalg.norm(X)
        if r < 1e-9 or r > Ro or r < cavity(X/r)*1.002: continue
        M = np.linalg.inv(grad(X)); E[i, j] = low(M)/meff*np.linalg.det(grad(X))        # per unit volume of the physical body
        P = M-np.trace(M)/3*np.eye(3); H, W = (P+P.T)/2, (P-P.T)/2; b = 1.5*(H**2).sum()+5/6*(W**2).sum()
        if b > 1e-8: worst = min(worst, low(M)/meff/b)
print(f'points in cloak {np.isfinite(E).sum()}, energy / mu_eff: min {np.nanmin(E):.2e}, median {np.nanmedian(E):.3f}, max {np.nanmax(E):.3f}; least ratio to the bound of Proposition 1: {worst:.4f}')
ink, soft = '#1a1a19', '#6b6a63'; plt.rcParams.update({'font.size': 9, 'font.family': 'sans-serif', 'text.color': ink, 'axes.labelcolor': soft})
fig, ax = plt.subplots(1, 3, figsize=(11, 3.9), gridspec_kw={'width_ratios': [1, 1, 1.27]}); t = np.linspace(0, 2*np.pi, 361)
ray = lambda th: np.array([np.cos(th), np.sin(th), 0.])
for k, f in ((0, lambda X: X), (1, Xi)):
    a = ax[k]
    for th in np.linspace(0, 2*np.pi, 37)[:-1]:
        u = ray(th); p = np.array([f(s*u) for s in np.linspace(cavity(u), Ro, 30)]); a.plot(p[:, 0], p[:, 1], color='#a9c5ea', lw=.8)
    for s in np.linspace(0, 1, 8)[1:-1]:
        p = np.array([f((cavity(ray(th))*(1-s)+Ro*s)*ray(th)) for th in t]); a.plot(p[:, 0], p[:, 1], color='#a9c5ea', lw=.8)
    p = np.array([f(cavity(ray(th))*ray(th)) for th in t]); a.fill(p[:, 0], p[:, 1], color='#d9d8d2'); a.plot(p[:, 0], p[:, 1], color=ink, lw=1.4)
    a.plot(Ro*np.cos(t), Ro*np.sin(t), color=ink, lw=1.4)
X0 = 1.45*ray(.62); ends = []
for k, p in ((0, X0), (1, Xi(X0))):
    q = p + .55*np.array([-p[1], p[0], 0]); ax[k].annotate('', q[:2], p[:2], arrowprops=dict(arrowstyle='-|>', color='#c2410c', lw=2)); ax[k].plot(*p[:2], 'o', color='#c2410c', ms=6)
ax[0].text(X0[0]+.1, X0[1]-.22, 'X', color=ink, fontsize=11); ax[1].text(Xi(X0)[0]+.1, Xi(X0)[1]-.24, 'Ξ(X)', color=ink, fontsize=11)
ax[0].set_title('a. Body with cavity and cloak', loc='left', fontsize=10); ax[1].set_title('b. Solid that the cloak must imitate', loc='left', fontsize=10)
im = ax[2].pcolormesh(g, g, np.log10(np.maximum(E, 1e-4)), cmap=LinearSegmentedColormap.from_list('b', ['#eaf1fb', '#7fb0ee', '#2a78d6', '#0d366b']), vmin=-3, vmax=1, shading='auto', rasterized=True)
p = np.array([cavity(ray(th))*ray(th) for th in t]); ax[2].fill(p[:, 0], p[:, 1], color='#d9d8d2'); ax[2].plot(p[:, 0], p[:, 1], color=ink, lw=1.4); ax[2].plot(Ro*np.cos(t), Ro*np.sin(t), color=ink, lw=1.4)
ax[2].set_title('c. Least energy of rigid rotation', loc='left', fontsize=10)
c = fig.colorbar(im, ax=ax[2], ticks=range(-3, 2), shrink=.8); c.ax.set_yticklabels(['0.001', '0.01', '0.1', '1', '10']); c.set_label(r'energy / $\mu_{\rm eff}$  (must be 0)'); c.outline.set_visible(False)
for a in ax: a.set_aspect('equal'); a.axis('off'); a.set_xlim(-2.1, 2.1); a.set_ylim(-2.1, 2.1)
fig.tight_layout(); fig.savefig('figure.png', dpi=170); fig.savefig('figure.pdf')
