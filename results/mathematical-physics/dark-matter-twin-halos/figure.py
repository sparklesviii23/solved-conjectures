import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from twin import *
c = 2.; F = Table(c); B, O, I, G = '#2a78d6', '#eb6834', '#0b0b0b', '#e6e5e0'; plt.rcParams.update({'font.size': 9, 'axes.edgecolor': '#898781', 'text.color': I, 'axes.labelcolor': '#52514e', 'xtick.color': '#52514e', 'ytick.color': '#52514e', 'font.family': 'sans-serif'})
f, ax = plt.subplots(1, 3, figsize=(11, 3.5), facecolor='white')
for a in ax: a.grid(color=G, lw=.7); a.set_axisbelow(True); a.spines[['top', 'right']].set_visible(False)
r = np.linspace(0, 1, 200); q = c*r*r; ax[0].plot(r, 0*r+1, color=B, lw=2); ax[0].plot(r, (1+c)*(1-q/3)/(1+q)**3, color=O, lw=2); ax[0].set(xlabel='radius r', ylabel='halo density (halo 1 = 1)', ylim=(0, 3.15), title='The two halos differ'); ax[0].text(.62, 1.07, 'halo 1'); ax[0].text(.24, 2.35, 'halo 2')
for R, x in ((.1, .02), (.4, .02), (.7, .02)):
    m = np.sqrt(W2(R*R, c)); v = np.linspace(0, m*.9999, 150); u = np.linspace(.03, .97, 13)*m; ax[1].plot(v, [P2(R, t, c) for t in v], color=O, lw=2, label='halo 2' if R == .1 else None); ax[1].plot(u, [P1(R, t, c, F) for t in u], 'o', ms=5.5, mfc='white', mec=B, mew=1.6, label='halo 1' if R == .1 else None); ax[1].text(.02, P2(R, 0., c)-.45, 'R = %.1f' % R)
ax[1].set(xlabel='line-of-sight velocity', ylabel='density of stars P(R, v)', title='Their line-of-sight data agree exactly', ylim=(0, None)); ax[1].legend(frameon=False)
rs = np.linspace(.03, .97, 60); be = []
from numpy.polynomial.legendre import leggauss
for s in rs:          # anisotropy of stars 1: integrate f1 over the velocity ellipse  r^2+v_r^2+v_t^2(1+c r^2) < 1
    g, w = leggauss(24); K = 1-s*s; k = np.sqrt(K)*(g+1)/2; ct = (g+1)/2; A, T = np.meshgrid(k, ct, indexing='ij'); W = (w*k**2)[:, None]*w[None, :]; vr = A*T; vt = A*np.sqrt(1-T*T)/np.sqrt(1+c*s*s); h = F(s*s+vr**2+vt**2, s*vt)*W; be.append(1-(h*vt**2).sum()/2/(h*vr**2).sum())
ax[2].plot(rs, be, color=B, lw=2); ax[2].plot(rs, 0*rs, color=O, lw=2); ax[2].text(.62, .015, 'halo 2: isotropic'); ax[2].text(.08, np.interp(.3, rs, be)-.05, 'halo 1'); ax[2].set(xlabel='radius r', ylabel=r'velocity anisotropy $\beta$', title='The stars move differently'); print('beta1(0.5) = %.4f, range %.3f to %.3f' % (np.interp(.5, rs, be), min(be), max(be)))
f.tight_layout(); f.savefig('twin.png', dpi=170)
