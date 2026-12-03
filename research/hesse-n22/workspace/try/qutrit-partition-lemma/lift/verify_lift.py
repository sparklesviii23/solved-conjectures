"""Check exact clone normalization and the conditioning identity on a small unequal fixture."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial, prod

def det(x):
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))*
               prod(x[i][p[i]] for i in range(3)) for p in permutations(range(3)))

def verify():
    # Two distinct copies of one flag after splitting a sharp flag effect;
    # two plane ONBs have equal weights 1/2. The original system has five labels.
    vs=[(0,0,1),(1,0,0),(0,1,0),(3,4,0),(-4,3,0)]
    c=[F(1),F(1,2),F(1,2),F(1,2),F(1,2)]
    norms=[sum(x*x for x in v) for v in vs]
    assert all(sum(w*F(v[i]*v[j],n) for v,w,n in zip(vs,c,norms))==int(i==j)
               for i in range(3) for j in range(3))
    def volume(T):
        return F(det([vs[i] for i in T])**2,prod(norms[i] for i in T))
    triples=list(combinations(range(5),3))
    q={t:volume(t)*prod(c[i] for i in t) for t in triples}
    assert sum(q.values())==1 and all(sum(q[t] for t in triples if i in t)==c[i] for i in range(5))
    copies=[i for i,w in enumerate(c) for _ in range(int(2*w))]
    clone={}; conditional={}
    for t in combinations(range(6),3):
        u=sorted(set(range(6))-set(t))
        key=tuple(tuple(sorted(copies[j] for j in s)) for s in (t,u))
        w=prod(volume(s) for s in key)
        if w:clone[key]=clone.get(key,0)+w
    for t in triples:
        for u in triples:
            if all(t.count(i)+u.count(i)==2*c[i] for i in range(5)) and q[t]*q[u]:
                conditional[t,u]=q[t]*q[u]
    a=sum(clone.values());b=sum(conditional.values())
    assert a*b>0 and set(clone)==set(conditional)
    assert all(w*b==conditional[key]*a for key,w in clone.items())
    assert all(sum(w*(int(i in t)+int(i in u)) for (t,u),w in clone.items())/(2*a)==c[i] for i in range(5))
    # k=3 Gurvits square-free coefficient conversion.
    assert F(3**9,factorial(3))*F(1,2)*F(4,9)**7==F(4096,729)
    print('  Rational-weight replication: exact marginals and conditioned-triple identity on an unequal fixture.')
