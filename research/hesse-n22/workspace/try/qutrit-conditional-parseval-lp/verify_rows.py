"""Exact LP on the supplied binary64 *row data*, read using only the standard library."""
from fractions import Fraction as F
from pathlib import Path
import json,sys

def linear(A,b):
    M=[list(row)+[v] for row,v in zip(A,b)]
    n=len(M)
    for j in range(n):
        k=next(k for k in range(j,n) if M[k][j])
        M[j],M[k]=M[k],M[j]
        p=M[j][j]
        M[j]=[v/p for v in M[j]]
        for k in range(n):
            if k!=j and M[k][j]:
                p=M[k][j]
                M[k]=[x-p*y for x,y in zip(M[k],M[j])]
    return [r[-1] for r in M]

def check(doc,mutation=''):
    # Stored JSON floats round-trip to their original IEEE binary64 values.
    A=[[F(v) for v in row[:-1]] for row in doc['rows']]
    b=[F(row[-1]) for row in doc['rows']]
    free=set(doc['free']); fixed=set(doc['fixed'])
    cols=doc['basis']
    count=len(b)
    assert len(doc['labels'])==count and all(len(row)==146 for row in A)
    assert len(set(cols))==len(cols) and all(0<=j<146 for j in cols)
    if mutation=='loss': b=[F(0)]*count
    if mutation=='duplicate': A[-1]=A[0];b[-1]=b[0]
    M=[[r[j] for j in cols] for r in A]
    assert len(cols)==count
    x=linear(M,[-v for v in b])
    w=linear(list(zip(*M)),[-F(j==0) for j in cols])
    if mutation=='weight': w[0]*=-1
    assert min(w)>0
    assert all(v>=0 for j,v in zip(cols,x) if j not in free)
    assert not (fixed & set(cols))
    obj=sum(v for j,v in zip(cols,x) if j==0)
    assert obj==sum(u*v for u,v in zip(w,b)) and obj>F(1,12)
    for j,col in enumerate(zip(*A)):
        g=F(j==0)+sum(x*y for x,y in zip(w,col))
        if j in free: assert g==0
        elif j not in fixed: assert g>=0
    # Invertibility forces uniqueness on this support at this objective:
    # each nonfree basic variable is strictly positive.
    assert all(v>0 for j,v in zip(cols,x) if j not in free)
    return obj,w
def check_deletions(doc):
    rows=[[F(v) for v in r] for r in doc['rows']]
    assert len(doc['deletions'])==len(rows)
    for skip,primal in enumerate(doc['deletions']):
        x=[F(v) for v in primal]
        assert len(x)==len(rows[0])-1 and x[0]<F(1,12)
        assert all(v>=0 for j,v in enumerate(x) if j not in doc['free'])
        assert all(x[j]==0 for j in doc['fixed'])
        for j,r in enumerate(rows):
            if j!=skip: assert sum(a*b for a,b in zip(r,x))+r[-1]<=0

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    docs=json.loads(Path(sys.argv[1]).read_text())
    assert set(docs)=={'Core-4-ordered','Core-4-summed','G1-ordered','G1-summed'}
    for name,doc in docs.items():
        assert set(doc['free'])==set(range(1,28))-{20}
        assert set(doc['fixed'])=={20,145 if name.startswith('Core-4') else 144}
        v,w=check(doc)
        for mutation in ('loss','duplicate','weight'):
            try: check(doc,mutation)
            except (AssertionError,StopIteration): continue
            raise RuntimeError('Mutation survived')
        print(f'exact {name}: finite support {len(w)}, 3/3 mutations rejected; floor tau*10^9 = {v*10**9//1}')

        sub=doc['threshold_support']
        assert all((label,row) in list(zip(doc['labels'],doc['rows'])) for label,row in zip(sub['labels'],sub['rows']))
        assert sub['fixed']==doc['fixed'] and sub['free']==doc['free']
        check(sub)
        check_deletions(sub)
        sub['deletions'][0][0]=1.0
        try: check_deletions(sub)
        except AssertionError: pass
        else: raise RuntimeError('Invalid deletion primal survived')
        print(f"exact {name}: threshold support {len(sub['rows'])}, every single deletion feasible below 1/12; deletion mutation rejected")
