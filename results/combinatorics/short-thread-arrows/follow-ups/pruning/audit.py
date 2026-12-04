"""Generate and independently verify an explicit certificate for (1,1[13]); calculate the finite catalogue bound."""
from forks import A,protected,E
from itertools import combinations
from functools import reduce
from operator import xor
from pathlib import Path
import json
# Independent raw rule checker: edge digits in {0,1,2}: unmarked, oriented away from parent, toward parent.
# 0 is the hub; 1,3,6 are fresh leaves. At v=2 all three ports are constrained together.
edges=((0,1),(0,2),(2,3),(2,4),(4,5),(5,6))
internal=(2,4,5)
def safe(s):
    return not(s[0] == s[1] != '0')
def options(s):
    for i,c in enumerate(s):
        if c!='0':continue
        for sign in '12':
            t=s[:i]+sign+s[i+1:]
            for v in internal:
                ports=[]
                for k,(a,b) in enumerate(edges):
                    if v not in (a,b):continue
                    o=int(t[k]);ports.append((3-o if v==b and o else o))
                if len(set(ports))==1 and 0 not in ports:break
            else:yield t

from functools import cache
@cache
def p(s):return safe(s) and all(any(p(u) for u in options(t)) for t in options(s))
def certificate():
    initial='000000'
    assert p(initial)
    rows={};stack=[initial]
    while stack:
        s=stack.pop()
        if s in rows:continue
        rows[s]={t:next(u for u in options(t) if p(u)) for t in options(s)}
        stack.extend(rows[s].values())
    return rows
def audit(rows):
    assert '000000' in rows
    for s,opts in rows.items():
        assert safe(s) and set(options(s))==set(opts)
        for t,u in opts.items(): assert u in rows and u in set(options(t))
    return len(rows),sum(map(len,rows.values()))
def catalog():
    cuts=[]
    for k in range(2,len(A)+1):
        for a in combinations(range(len(A)),k):
            if sum(A[i].n for i in a)>12 or any(set(c)<=set(a) for c in cuts):continue
            if reduce(xor,(A[i].g(E) for i in a),0) or not protected(tuple(A[i] for i in a))[0]:continue
            cuts.append(a)
    signatures=[s for k in range(10) for s in combinations(range(9),k) if not {0,1,2}.issubset(s)]
    survivors=[s for s in signatures if not any(set(c).issubset(s) for c in cuts)]
    maxedges=max(sum(A[i].n for i in s) for s in survivors)
    print('minimal positive edge<=12 cuts',len(cuts))
    for c in cuts:print(' '.join(A[i].desc for i in c))
    print('448 signatures after leaf/twin preprocessing;',len(survivors),'left, maximum remaining mass',maxedges)
    print('survivor size histogram',dict(sorted(__import__('collections').Counter(map(len,survivors)).items())))
if __name__=='__main__':
    target=Path(__file__).with_name('fork6.json')
    target.write_text(json.dumps(certificate(),indent=1,sort_keys=True)+'\n')
    print('raw independent certificate',audit(json.loads(target.read_text())))
    assert all(b.g(E)==b.n%2 for b in A)
    catalog()
