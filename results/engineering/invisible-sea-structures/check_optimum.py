"""Ring cloaks around a vertical cylinder (surface to bed): the scattering is made small by optimisation of the ring depths, but it does not become zero. E = sum over n of sin^2(phase), relative to the cylinder alone."""
import json, numpy as np; from scipy.optimize import least_squares; from rings import solve
a, K, NM = .5, 1., 9; rng = np.random.default_rng(0)
def sines(d, w, M=10, nm=NM):
    ri = [(a+w*(j+1)/len(d), float(x)) for j, x in enumerate(d)]; t = np.array([float(solve(ri, 1., K, n, M=M, cyl=a)) for n in range(nm)]); return t/np.sqrt(1+t*t)
c = sines([1.], .5); wt = np.r_[1, np.full(NM-1, np.sqrt(2))]; E0 = ((wt*c)**2).sum(); print('  cylinder alone, sin(phase):', np.array2string(c[:6], precision=2)); res = {}; sure = True
for m in (1, 2, 4, 6):
    best = None; w = .5*m+.5
    for s in range(4):
        r = least_squares(lambda d: wt*sines(d, w), rng.uniform(.4, 1.6, m), bounds=(.08, 4.), max_nfev=40); best = r if best is None or r.cost < best.cost else best
    x = sines(best.x, w, M=60, nm=26); err = abs(sines(best.x, w, M=90, nm=26)-x).max(); sure &= abs(x).max() > 10*err; E = ((np.r_[1, np.full(25, np.sqrt(2))]*x)**2).sum()/E0; res[m] = (E, best.x.tolist(), x.tolist()); print(f'  {m} rings, outer radius {a+w}: E = {E:.2e}, depths', np.round(best.x, 3), 'largest |sin(phase)| for all n:', f'{abs(x).max():.1e}', 'numerical error', f'{err:.0e}', flush=True)
json.dump(dict(cyl=sines([1.], .5, M=30, nm=26).tolist(), res=res), open('optimum.json', 'w')); E = [res[m][0] for m in res]
print('PASS' if sure and E[-1] < .05 else 'FAIL', 'optimised ring cloaks: small scattering, more than 10 times the numerical error')
