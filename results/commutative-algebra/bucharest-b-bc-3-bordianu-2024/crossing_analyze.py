# Analysis of real crossings q*(n) (crossing_large.py output):
#   slope a and offset c of q*(n) = a n + c + e(n); e(n) by n mod 2, 3, 6; spectrum of e(n) on runs of consecutive n;
#   path - cycle shifts delta(n) = q*_path - q*_cycle and the density 1 - mean(delta) they predict;
#   doubling differences q*(2n) - 2 q*(n);  check h(n) = floor(q*(n)).
# Replay: python -I crossing_analyze.py cross_*.jsonl
import sys, json
import numpy as np
R = {}
for fn in sys.argv[1:]:
    for l in open(fn):
        d = json.loads(l); R[d['n']] = d
ns = np.array(sorted(R))
X4 = ('I', 'J', 'SI', 'SJ')
Q = {X: np.array([R[n]['q' + X] for n in ns]) for X in X4}
Hh = {X: np.array([R[n]['h' + X] for n in ns]) for X in X4}
print('%d values of n in [%d, %d]' % (len(ns), ns[0], ns[-1]))
for X in X4:
    bad = np.sum(np.floor(Q[X]) != Hh[X]); g = sum(not R[n]['g' + X] for n in ns)
    print('h = floor(q*) fails for %s: %d;  grid check failures: %d' % (X, bad, g))
# doubling pairs
print('\nq*(2n) - 2 q*(n):')
pairs = [n for n in ns if 2 * n in R]
for n in pairs:
    print('%9d ' % n + '  '.join('%s %+.6f' % (X, R[2 * n]['q' + X] - 2 * R[n]['q' + X]) for X in X4))
# slope from the largest doubling pairs: a = (q*(2n) - q*(n)) / n
if pairs:
    big = [n for n in pairs if n >= max(pairs) / 8]
    for X in X4:
        a = [(R[2 * n]['q' + X] - R[n]['q' + X]) / n for n in big]
        print('slope %s from doubling pairs n >= %d: %s' % (X, min(big), ' '.join('%.10f' % v for v in a)))
# fits on n >= 10^4
m = ns >= 10000
print('\nleast-squares fits on %d values with n >= 10^4:' % m.sum())
A = {}
for X in X4:
    M = np.vstack([ns[m], np.ones(m.sum())]).T
    a, c = np.linalg.lstsq(M, Q[X][m], rcond=None)[0]; A[X] = (a, c)
    e = Q[X][m] - (a * ns[m] + c)
    print('%s: q* = %.10f n %+.5f ; residual sd %.4f, range [%.4f, %.4f]' % (X, a, c, e.std(), e.min(), e.max()))
    for mod in (2, 3, 6):
        print('    n mod %d: ' % mod + ' '.join('%d:%+.4f' % (r, e[ns[m] % mod == r].mean()) for r in range(mod)))
# path - cycle shifts
print('\nshifts delta = q*(path) - q*(cycle):')
for P, C, lab in (('I', 'J', 'ideals'), ('SI', 'SJ', 'quotients')):
    dl = Q[P][m] - Q[C][m]
    eq_pred = np.mean(np.floor(Q[P][m]) == np.floor(Q[C][m]))
    print('%s: mean %.5f sd %.5f range [%.4f, %.4f]  ->  1 - mean = %.5f ; observed equality on these n %.5f' % (
        lab, dl.mean(), dl.std(), dl.min(), dl.max(), 1 - dl.mean(), eq_pred))
    for mod in (3, 6):
        print('    n mod %d: ' % mod + ' '.join('%d:%.4f' % (r, dl[ns[m] % mod == r].mean()) for r in range(mod)))
    # fractional part of q*(cycle) and delta: independence check (correlation)
    fr = Q[C][m] % 1.0
    print('    corr(frac q*_cycle, delta) = %+.4f ; mean frac %.4f' % (np.corrcoef(fr, dl)[0, 1], fr.mean()))
# spectrum of e(n) on runs of consecutive n
runs = []; s = 0
for i in range(1, len(ns) + 1):
    if i == len(ns) or ns[i] != ns[i - 1] + 1:
        if i - s >= 128: runs.append((s, i))
        s = i
for s, t in runs:
    print('\nrun [%d, %d]: top frequencies of e(n) (cycles per unit n) and amplitudes' % (ns[s], ns[t - 1]))
    for X in X4:
        a, c = A[X]; e = Q[X][s:t] - (a * ns[s:t] + c); e = e - e.mean()
        F = np.abs(np.fft.rfft(e * np.hanning(len(e)))) * 2 / (0.5 * len(e)); fr = np.fft.rfftfreq(len(e))
        top = np.argsort(F)[::-1][:4]
        print('  %s sd %.4f: ' % (X, e.std()) + ' '.join('f=%.4f A=%.4f' % (fr[i], F[i]) for i in top))
