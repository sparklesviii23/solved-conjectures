"""Figure 2: wave fields at the design frequency and the error against frequency.  Reads waves.npz (made by: waves.py sweep)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap as LC
z = np.load('waves.npz'); om, E = z['om'], z['E']; ink, soft = '#191919', '#666666'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#9c9c9c', 'text.color': ink, 'axes.labelcolor': ink, 'xtick.color': soft, 'ytick.color': soft, 'pdf.fonttype': 42})
fig = plt.figure(figsize=(8.2, 6.3)); top = fig.add_gridspec(1, 3, left=.02, right=.9, top=.94, bottom=.56, wspace=.04); cm = LC.from_list('d', ['#0b3a75', '#257de0', '#efefef', '#f47230', '#8a3208'])
for i, t in enumerate(('a. Cavity without a cloak', 'b. Cavity with the free rotor cloak', 'c. Very small hole')):
    ax = fig.add_subplot(top[i]); xy, u = z[f'xy{i}'], z[f'u{i}'][..., 0]; c = lambda a: np.concatenate([a, a[:, :1]], 1)
    im = ax.pcolormesh(c(xy[..., 0]), c(xy[..., 1]), c(u), cmap=cm, vmin=-1.6, vmax=1.6, shading='gouraud', rasterized=True); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(t, fontsize=9, loc='left')
    if i < 2: ax.fill(xy[0, :, 0], xy[0, :, 1], color='#d9d8d2', ec=ink, lw=.8)
    if i == 1: f = np.linspace(0, 2*np.pi, 200); ax.plot(np.cos(f), np.sin(f), color=ink, lw=.8, ls=(0, (4, 3)))
cb = fig.colorbar(im, cax=fig.add_axes([.915, .6, .014, .3]), ticks=[-1.5, 0, 1.5]); cb.outline.set_visible(False); cb.set_label('horizontal displacement', fontsize=8); cb.ax.tick_params(labelsize=8, length=2)
ax = fig.add_axes([.085, .085, .68, .4]); ax.axvspan(2.5, 6, color='#f3f3f1', lw=0); ax.text(2.55, 1.35, 'design band of the heavy rotors', fontsize=8, color=soft, va='bottom')
import waves as w; s2 = om*om; j, x = w.heavy(); good = [om > 0, ~w.unsuitable(w.light(s2), .5), ~w.unsuitable(w.double(s2), .5), ~w.unsuitable(j*s2, x)]
ax.text(7.12, .0018, 'dotted: the effective material\nis not strongly elliptic, and the\nvalue is not reliable', fontsize=8, color=soft, va='center', clip_on=False)
for k, col, lab, y in ((0, '#666666', 'no cloak', .8), (1, '#257de0', 'light rotors, designed\nfor frequency 4', .22), (2, '#f47230', 'light rotors, designed\nfor frequencies 3 and 5', .045), (3, '#00b894', 'heavy rotors, designed\nfor the band', .009)):
    ok = good[k]; ax.plot(om, np.where(ok, E[:, k], np.nan), color=col, lw=2, solid_joinstyle='round'); bad = ~ok | np.r_[~ok[1:], False] | np.r_[False, ~ok[:-1]]; ax.plot(om, np.where(bad, E[:, k], np.nan), color=col, lw=1.1, ls=(0, (1, 1.6))); ax.plot([7.12, 7.3], [y, y], color=col, lw=3, clip_on=False, solid_capstyle='round'); ax.text(7.4, y, lab, fontsize=8, va='center', clip_on=False)
ax.set_yscale('log'); ax.set_ylim(1e-5, 1.3); ax.set_xlim(.5, 7); ax.set_xlabel('frequency'); ax.set_ylabel('relative error of the field'); ax.grid(axis='y', color='#e6e6e6', lw=.6); ax.set_axisbelow(True)
for q in ('top', 'right'): ax.spines[q].set_visible(False)
ax.set_title('d. Difference from the field of the very small hole, outside the cloak', fontsize=9, loc='left', pad=14)
fig.savefig('figure_waves.png', dpi=170); fig.savefig('figure_waves.pdf', dpi=170); print('figure_waves written')
