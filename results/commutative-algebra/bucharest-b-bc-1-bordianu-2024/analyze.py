# Analysis of hd*.jsonl: conjectures 3.7, 3.16, 3.17 of arXiv:2411.10844. Replay: python3 -I analyze.py hd2000.jsonl
import json, sys
from collections import Counter
R = [json.loads(l) for l in open(sys.argv[1])]
N = R[-1]['n']
print('n range', R[0]['n'], N)
# 3.7 and 3.16(3)
print('3.7 fails:', [r['n'] for r in R if r['hI'] < (2*r['n']+1)//3])
print('3.16(3) fails:', [r['n'] for r in R if r['hJ'] < (2*r['n'])//3])
for a, b in (('SI','SJ'), ('I','J')):
    d = Counter(r['h'+a]-r['h'+b] for r in R)
    print('h%s-h%s distribution' % (a, b), dict(d))
    bad = [(r['n'], r['h'+a]-r['h'+b]) for r in R if r['h'+a]-r['h'+b] not in (0, 1)]
    print('  outside {0,1}:', bad[:20])
    for lo in (3, 500, 1000, 1500):
        S = [r for r in R if r['n'] >= lo]
        if S: print('  equality freq n>=%d: %.4f' % (lo, sum(r['h'+a]==r['h'+b] for r in S)/len(S)))
# slopes
for key in ('I','SI','J','SJ'):
    h = {r['n']: r['h'+key] for r in R}
    incs = Counter(h[n]-h[n-1] for n in h if n-1 in h)
    print(key, 'h(N)/N=%.5f' % (h[N]/N), 'slope over [N/2,N] = %.5f' % ((h[N]-h[N//2])/(N-N//2)), 'increments', dict(incs))
