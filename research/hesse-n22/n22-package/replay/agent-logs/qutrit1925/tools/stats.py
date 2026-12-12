"""Descriptive counts of an explicit certificate file (no verification)."""
import gzip, json, sys, hashlib
from collections import Counter
from fractions import Fraction as Q
for path in sys.argv[1:]:
    raw = open(path, 'rb').read()
    d = json.loads(gzip.decompress(raw))
    print('==', path.split('/')[-1], 'sha256', hashlib.sha256(raw).hexdigest(), 'bytes', len(raw), 'json bytes', len(gzip.decompress(raw)))
    print('keys', list(d.keys()), 'v', d['v'], 'scale', d['scale'], 'scale=2^%d' % (d['scale'].bit_length()-1) if d['scale'] & (d['scale']-1) == 0 else '')
    z = d['z']; print('len z', len(z), 'delta = z[-1]/scale =', Q(z[-1], d['scale']), '84 delta =', Q(84*z[-1], d['scale']), 'nonzero z', sum(1 for t in z if t))
    for name in ('triples', 'quartets', 'kernels'):
        g = d[name]
        rows = [len(t[-2]) for t in g]; ent = [len(t[-1]) for t in g]
        assert all(n*(n+1)//2 == m for n, m in zip(rows, ent))
        print(name, len(g), 'rows', sum(rows), 'max rows', max(rows), 'lower entries', sum(ent), 'modes', dict(sorted(Counter(t[0] for t in g).items())))
    t = d['triples']
    print(' triple (i,j)', dict(Counter((x[0], x[1], x[2]) for x in t if x[0] == 'P')), 'P blocks i=j:', sum(1 for x in t if x[0]=='P' and x[1]==x[2]))
    print(' triple (mode,i,j) non-P', len(Counter((x[0], x[1], x[2]) for x in t if x[0] != 'P')))
    print(' triple subsets', dict(Counter(tuple(x[4]) for x in t)))
    print(' triple factor lists distinct', len(Counter(tuple(x[3]) for x in t)), 'with negative tag', sum(1 for x in t if any(a < 0 for a in x[3])))
    print(' triple column lengths', dict(Counter(len(r[1]) for x in t for r in x[5])), 'row tags max degree', max(len(r[0]) for x in t for r in x[5]), 'max edges', max(len(r[2]) for x in t for r in x[5]))
    q = d['quartets']
    print(' quartet subsets', dict(Counter(tuple(x[1]) for x in q)), 'generators per row max', max(len(r) for x in q for r in x[2]), 'col lengths', dict(Counter(len(g[1][0]) for x in q for r in x[2] for g in r)))
    k = d['kernels']
    print(' kernels (mode,e)', dict(sorted(Counter((x[0], x[1]) for x in k).items())))
    if k and isinstance(k[0][2][0][0], list) and k[0][2][0] and isinstance(k[0][2][0][1], list) and (k[0][2][0][0] == [] or isinstance(k[0][2][0][0][0], int)) and len(k[0][2][0]) == 2 and isinstance(k[0][2][0][1][0] if k[0][2][0][1] else [], list):
        print(' affine-tagged kernel generators', dict(Counter(tuple(g[0]) for x in k for g in x[2])))
    else:
        print(' kernel generator col lengths', dict(Counter(len(g[0]) for x in k for g in x[2])))
    zz = d['zeros']
    print(' zeros', len(zz), 'by (array k, length)', dict(sorted(Counter((x[0], len(x[1])) for x in zz).items())))
    tr = d['transfer']
    print(' transfers', len(tr), 'by eliminated slot', dict(sorted(Counter(x[4] for x in tr).items())), 'by endpoint type', dict(Counter('I' if x[1] == -1 else ('P' if x[1] == x[2] else 'outer') for x in tr)))
