import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from circle import bem
ink, mut, grid = '#1a1a19', '#6b6a66', '#e4e3df'; c1, c2 = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.size': 9.5, 'text.color': ink, 'axes.edgecolor': mut, 'axes.labelcolor': ink, 'xtick.color': mut, 'ytick.color': mut})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.1), facecolor='#fcfcfb')
g = np.geomspace(.5, 1.2e-3, 70); p = np.unwrap([np.angle(bem(2., 1-x)[1]) for x in g])/(2*np.pi); a.plot(g, p, color=c1, lw=2); a.axhline(1, color=mut, lw=1, ls=(0, (4, 3))); x = 1-0.986490460; a.plot([x], [1], 'o', ms=9, color=c1, mec='#fcfcfb', mew=2)
a.annotate('exactly invisible:\nR = 0, T = 1', (x, 1), (.1, 1.28), arrowprops=dict(arrowstyle='-', color=mut, lw=.8), color=ink); a.set_xscale('log'); a.invert_xaxis(); a.set_xlabel('gap to the surface / depth of the centre'); a.set_ylabel('phase shift of the wave / 360°'); a.set_title('Submerged circle in deep water, Ks = 2 (exists, Theorem 4)', loc='left', fontsize=10)
d = json.load(open('optimum.json')); n = np.arange(14); C = abs(np.array(d['cyl']))[:14]; O = abs(np.array(d['res']['6'][2]))[:14]
b.semilogy(n, C, 'o-', color=c2, lw=2, ms=6, mec='#fcfcfb'); b.semilogy(n, O, 'o-', color=c1, lw=2, ms=6, mec='#fcfcfb'); b.set_ylim(1e-14, 3); b.text(1.3, 1e-9, 'cylinder alone', color=ink); b.text(6.3, 1.2e-3, 'with 6 optimised rings', color=ink)
b.set_xlabel('angular mode n'); b.set_ylabel('scattering amplitude |sin(phase)|'); b.set_title('Ring cloak of a cylinder (never zero, Theorem 2)', loc='left', fontsize=10)
for q in (a, b): q.set_facecolor('#fcfcfb'); q.grid(color=grid, lw=.7); q.set_axisbelow(True); [q.spines[k].set_visible(False) for k in ('top', 'right')]
fig.tight_layout(); fig.savefig('invisible.png', dpi=160)
