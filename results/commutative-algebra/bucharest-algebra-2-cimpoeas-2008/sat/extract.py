# extract.py map out n cyc : print chosen intervals "c e" (digit strings), rotations expanded if cyc
import sys
mp = [l.split() for l in open(sys.argv[1])]
n = int(sys.argv[3]); cyc = sys.argv[4] == 'cyc'
true = set()
for l in open(sys.argv[2]):
    if l.startswith('v'):
        for t in l.split()[1:]:
            t = int(t)
            if t > 0: true.add(t)
res = set()
for i, (c, e) in enumerate(mp, 1):
    if i in true:
        if cyc:
            for j in range(n): res.add((c[j:] + c[:j], e[j:] + e[:j]))
        else: res.add((c, e))
for c, e in sorted(res): print(c, e)
