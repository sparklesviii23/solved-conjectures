"""Independent exact sum over ordered triples for every scalar moment term."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
if not __debug__:raise ValueError('enable assertions')
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def test(c,w,axes):
    P=[[int(i==j) for j in range(3)] for i in range(3)]
    d=dot(axes,axes)
    P.extend([[int(i==j)-Q(2*axes[i]*axes[j],d) for j in range(3)] for i in range(3)])
    u=[3*w]*3+[3-3*w]*3
    assert all(sum(a*x[i]*x[j] for a,x in zip(u,P))==3*int(i==j) for i in range(3) for j in range(3))
    B=sum(t*t for t in u)/9
    p=replay.Proof(c)
    assert p.lo<=B<=p.hi and p.n==6 and not c['variance']
    costs=[]
    for i,x in enumerate(P):
        z=[Q(i+1,7),Q(i-3,4),1]
        costs.append([a-dot(z,x)*b for a,b in zip(z,x)])
    s=list(map(lambda a:dot(a,a),costs))
    G=[[dot(v,x) for x in P] for v in P]
    R=[[dot(v,x) for x in P] for v in costs]
    total=0
    for sign,ex,a,b,k,C in c['pair']:
        for i,j in permutations(range(6),2):
            x=G[i][j]**2
            y=R[i][j]**2
            f=(s[i],y,(1-x)*s[i]-y)[k]
            t=B-p.lo if sign==1 else p.hi-B
            # The polynomial is repeated over n-2 completions of the pair.
            total+=C*((p.n-2)*9*t)*u[i]**ex[0]*u[j]**ex[1]*x**a*(1-x)**b*f
    p.bands()
    calc=0
    for e,arr in p.C.items():
        g=len(set(permutations(e)))
        for perm in permutations(range(6),3):
            factor=prod(u[i]**j for i,j in zip(perm,e))*Q(g,6)
            for i,words in zip(perm,arr):
                for (a,b,ed),C in words.items():
                    val=s[i] if a<0 else R[i][perm[a]]*R[i][perm[b]]
                    val*=prod(G[perm[j//4]][perm[j%4]] for j in ed)
                    calc+=factor*C*val
    assert calc==total*p.mult and total>0
    print(len(c['pair']),'terms, B',B,'direct sum equals collected sum')
c=replay.read(sys.argv[1])
test(c,Q(7,8),[2,3,7])
test(c,Q(1,16),[-2,5,11])
print('PASS')
