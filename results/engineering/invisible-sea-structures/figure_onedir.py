"""Figure 2 of the paper.  `figure_onedir.py compute a b c ...` computes the scattering for these incidence angles (degrees) and
prints them; the stored values are in onedir_angles.json.  Without arguments it draws onedir.png."""
import json, sys
import numpy as np
D = np.load('beds.npz'); q = D['post']; n = q.shape[0]; N = 2*n - 2; ix = abs(np.arange(N) - N//2); eta = q[np.ix_(ix, ix)]
p = dict(zip(('k', 'R', 'L', 'cut', 'post', 'rin'), D['post_p'])); th = np.arange(96)*2*np.pi/96
if sys.argv[1:2] == ['compute']:
    from volume3d import Volume
    o = Volume(p['k'], p['R'], eta, p['L'], M=8, cut=p['cut'], post=p['post'], rin=p['rin'])
    for a in sys.argv[2:]: o.solve(np.radians(float(a))); print(json.dumps([float(a), float(abs(o.far(th)).max())]), flush=True)
    sys.exit()
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
ink, mut, grid, bg, blue, red = '#1a1a19', '#6b6a66', '#e4e3df', '#fcfcfb', '#2a78d6', '#eb6834'
plt.rcParams.update({'font.size': 9.5, 'text.color': ink, 'axes.edgecolor': mut, 'axes.labelcolor': ink, 'xtick.color': mut, 'ytick.color': mut})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.3), facecolor=bg, gridspec_kw=dict(width_ratios=[1.05, 1]))
x = (np.arange(N) - N//2)*p['L']/N; w = abs(x) < 11.5; m = eta[np.ix_(w, w)]; lim = .115
im = a.imshow(100*m.T, extent=[x[w][0], x[w][-1]]*2, origin='lower', cmap=LinearSegmentedColormap.from_list('d', ['#1f5fb0', '#8fb6e6', '#eeede9', '#f3b08f', '#c44d18']), vmin=-100*lim, vmax=100*lim, interpolation='bilinear')
t = np.linspace(0, 2*np.pi, 200); a.plot(10*np.cos(t), 10*np.sin(t), color=mut, lw=.8, ls=(0, (4, 3))); a.add_patch(plt.Circle((0, 0), .1, color=ink)); a.annotate('post', (0, 0), (1.1, 1.2), color=ink, fontsize=9)
a.annotate('', (-7.6, -10.6), (-11.2, -10.6), arrowprops=dict(arrowstyle='-|>', color=ink, lw=1.4)); a.text(-7.2, -10.95, 'wave', color=ink, fontsize=9)
c = fig.colorbar(im, ax=a, fraction=.046, pad=.03); c.set_label('height of the bed, % of the water depth'); c.outline.set_visible(False); a.set_xlabel('x / water depth'); a.set_ylabel('y / water depth'); a.set_title('Seabed that hides a post', loc='left', fontsize=10)
d = np.array(sorted(json.load(open('onedir_angles.json')))); g = np.r_[d[:, 0], 180 - d[::-1, 0]]; f = np.r_[d[:, 1], d[::-1, 1]]
b.semilogy(g, f, color=blue, lw=2); b.plot([0, 180], [d[0, 1]]*2, 'o', color=blue, ms=8, mec=bg, mew=1.5, clip_on=False); b.axhline(.09412, color=red, lw=2); b.set_ylim(1e-7, 10); b.set_xlim(0, 180); b.set_xticks(range(0, 181, 30))
b.text(62, .035, 'post alone, all directions', color=ink); b.text(70, 1.6, 'post and bed', color=ink); b.text(9, 4.2e-7, '0° and 180°: zero up to the error of the grid', color=ink)
b.set_xlabel('direction of the incident wave (degrees)'); b.set_ylabel('largest scattering amplitude'); b.set_title('Invisible for one direction and its opposite', loc='left', fontsize=10)
b.grid(color=grid, lw=.7); b.set_axisbelow(True)
for q in (a, b): q.set_facecolor(bg); [q.spines[k].set_visible(False) for k in ('top', 'right')]
fig.tight_layout(); fig.savefig('onedir.png', dpi=160)
