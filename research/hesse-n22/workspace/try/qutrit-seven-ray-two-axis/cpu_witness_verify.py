"""Interval/rational replay of two qualifying witnesses with opposite weighted G1+ scores."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt,prod
from pathlib import Path
import json
import subprocess
import sys
import zipfile

ZERO=(F(0),F(0));ONE=(F(1),F(0))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scl(x,a):return (x[0]*a,x[1]*a)
def conj(x):return (x[0],-x[1])
def abs2(x):return x[0]*x[0]+x[1]*x[1]
def sumc(g):return tuple(map(sum,zip(*g)))
def dagger(A):return [[conj(A[i][j]) for i in range(len(A))] for j in range(len(A[0]))]
def tr(A):return sum(A[i][i][0] for i in range(len(A)))
def mm(A,B):return [[sumc(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def scale(A,b):return [[scl(x,b) for x in row] for row in A]
def plus(A,B):return [[add(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def minus(A,B):return [[sub(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def decode(A,grid):return [[(F(x,grid),F(y,grid)) for x,y in row] for row in A]
def fro2(A):return sum(abs2(x) for r in A for x in r)
def det(A):
    a,b,c=A
    return add(sub(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0]))))
I=[[ONE if i==j else ZERO for j in range(3)] for i in range(3)]
def positive(A):
    assert A==dagger(A)
    return A[0][0][0]>0 and A[0][0][0]*A[1][1][0]>abs2(A[0][1]) and det(A)[0]>0
def sqrt_bounds(x):
    assert x>=0
    n=10**14;r=F(isqrt(x.numerator*n*n//x.denominator),n)
    return r,r if r*r==x else r+F(1,n)
def col(A,i):return [[row[i]] for row in A]
def cols(A,idx):return [[row[i] for i in idx] for row in A]
def inner(Y,x):return mm(mm(dagger(x),Y),x)[0][0][0]
def normcol(x):
    n=fro2(x);lo,hi=sqrt_bounds(n);assert lo>0
    return scale(x,1/hi),(hi-lo)/hi
def block(row,raw,Q,t,s,Y,grid):
    M=decode(row['M'],grid);H=decode(row['H'],grid);h=F(row['h'],grid)
    assert h>0 and positive(minus(H,scale(I,h)))
    f=row['start']-1;A=[];ea=0
    for j,k in enumerate(t):
        v=mm(Q[t[f]],raw[k]) if f>=0 and f!=j else raw[k]
        v,e=normcol(v);A.append(v);ea+=e
    A=[[a[i][0] for a in A] for i in range(3)]
    unitarity=sqrt_bounds(fro2(minus(mm(dagger(M),M),I)))[1]
    residual=sqrt_bounds(fro2(minus(A,mm(M,H))))[1]
    # The polar(M) correction has Frobenius norm <= ||M* M-I||_F.
    # Procrustes gives ||polar(A_true)-polar(M)||_F <= 2||A_true-polar(M)H||_F/h.
    eps=unitarity+2*(ea+residual+unitarity*sqrt_bounds(fro2(H))[1])/h
    assert eps<F(1,10000)
    L=[];R=[]
    for k in range(3):
        i,j=(k+1)%3,(k+2)%3;W=cols(M,[i,j]);v=col(M,k)
        Yi,Yj,Yk=Y[t[i]],Y[t[j]],Y[t[k]]
        D=mm(mm(dagger(W),minus(Yi,Yj)),W)
        disc=(D[0][0][0]-D[1][1][0])**2+4*abs2(D[0][1])
        lo,hi=sqrt_bounds(disc)
        head=sum(s[q] for q in t)/12-inner(Yk,v)-tr(mm(mm(dagger(W),Yj),W))-tr(D)/2
        # For any common two-axis unitary, compare the two labelled bases column by column.
        # Weighted absolute form error <= eps*(2+eps)*sum_{q in T} tr(Y_q).
        err=eps*(2+eps)*sum(s[q] for q in t)
        L.append(head+lo/2-err);R.append(head+hi/2+err)
    return max(L),max(R)

def verify(rec,mutation=None):
    assert __debug__
    grid=rec['grid'];r=decode(rec['rays'],grid);raw=[[[q] for q in row] for row in r]
    n=[fro2(a) for a in raw];P=[scale(mm(a,dagger(a)),1/n0) for a,n0 in zip(raw,n)]
    Q=[minus(I,a) for a in P]
    Y=[mm(mm(K,decode(rawcost,grid)),K) for K,rawcost in zip(Q,rec['cost'])]
    # Positivity on the supported plane, with an explicit positive pivot along its kernel.
    assert all(positive(plus(C,p)) and mm(C,p)==scale(I,0) for C,p in zip(Y,P))
    total=sum(map(tr,Y));Y=[scale(C,1/total) for C in Y];s=list(map(tr,Y))
    repeat_gap=F(1,20000)
    if mutation=='repeat':repeat_gap=F(1,1000)
    for i in range(7):
        for j in range(7):
            if i==j:continue
            H=minus(scale(I,(10*s[i]-s[j])/12-repeat_gap),minus(Y[i],Y[j]))
            assert positive(H)
    weights=[];volumes=[];ts=list(combinations(range(7),3))
    for wi,record in enumerate(rec['weights']):
        w=[F(v,sum(record['integers'])) for v in record['integers']];assert all(v>=0 for v in w)
        weights.append(w);S=scale(I,0)
        for a,p in zip(w,P):S=plus(S,scale(p,a))
        m=F(record['m'],grid)
        if mutation=='conditioning' and not wi:m*=2
        assert positive(minus(S,scale(I,m))) and positive(minus(scale(I,2*m),S))
        mass={}
        for t in ts:
            R=[[raw[k][i][0] for k in t] for i in range(3)]
            mass[t]=prod(w[k]/n[k] for k in t)*abs2(det(R))
        assert sum(mass.values())==det(S)[0]
        volumes.append({t:d/det(S)[0] for t,d in mass.items()})
    records={(tuple(k['T']),k['start']):k for k in rec['starts']}
    if mutation=='missing-start':records.pop(next(iter(records)))
    low={};high={}
    for t in ts:
        if all(not vol[t] for vol in volumes):continue
        assert all((t,k) in records for k in range(4))
        interval=[block(records[t,k],raw,Q,t,s,Y,grid) for k in range(4)]
        L,R=zip(*interval)
        low[t]=max(L)
        high[t]=max(R)
    neg=sum(v*high[t] for t,v in volumes[0].items() if v)
    good=sum(v*low[t] for t,v in volumes[1].items() if v)
    assert neg < (-F(1,1000) if mutation=='negative' else -F(1,4000))
    assert good > (F(1,20) if mutation=='rescue' else F(1,75))
    assert max(low.values())>F(1,75)
    # For each positive-volume triple, explicitly mix rotations of its anchored
    # starts with precisely the determinant weight fixed by the second witness.
    vol=volumes[1]; zero=scale(I,0);total_effects=[zero for _ in range(7)]
    mix=rec['mixture']
    for t,pvol in vol.items():
        if not pvol:continue
        group=[b for b in mix if tuple(sorted(b['labels']))==t]
        A=sum(a['a'] for a in group);assert A>0
        for b in group:
            i,j,k=b['labels'];a=F(b['a'],A)*pvol
            assert a>0
            X=mm(mm(Q[i],decode(b['m'],grid)),Q[i]);X=plus(X,scale(Q[i],(1-tr(X))/2))
            if mutation=='mixture-plane':X=plus(X,P[i])
            assert mm(P[i],X)==zero and tr(X)==1
            Xc=minus(Q[i],X);assert positive(plus(P[i],X)) and positive(plus(P[i],Xc))
            for idx,E in ((i,P[i]),(j,X),(k,Xc)):
                total_effects[idx]=plus(total_effects[idx],scale(E,a))
    sum_effects=zero
    for i,E in enumerate(total_effects):
        sum_effects=plus(sum_effects,E)
        if not weights[1][i]:assert E==zero;continue
        gap=F(1,2000) if mutation!='mixture-gap' else F(1,100)
        H=minus(scale(Q[i],tr(E)/12-gap),mm(mm(Q[i],E),Q[i]))
        assert positive(plus(H,P[i]))
    assert sum_effects==I
    print('EXACT second witness: volume-weighted full rotations reach 3/4 for EVERY admissible cost, with payoff >= (sum of active costs)/2000')
    print('EXACT all 42 repeated-label scores < -1/20000')
    print('EXACT first conditioning witness: volume-weighted optimized full two-axis score < -1/4000')
    print('EXACT second conditioning witness: same rays and cost, volume-weighted optimized full two-axis score > 1/75')
    print('EXACT best individual two-axis rotation > 1/75')

def load():
    path=Path(sys.argv[0]).resolve()
    if path.suffix=='.pyz':
        with zipfile.ZipFile(path) as z:return json.loads(z.read('cpu_witness.json'))
    return json.loads((path.parent/'cpu_witness.json').read_text())
if __name__=='__main__':
    if sys.argv[1:]==['--mutations']:
        for m in ['repeat','conditioning','negative','rescue','missing-start','mixture-plane','mixture-gap']:
            p=subprocess.run([sys.executable,'-IS',str(Path(sys.argv[0]).resolve()),m],cwd='/tmp',text=True,capture_output=True)
            assert p.returncode!=0 and 'AssertionError' in p.stderr,(m,p.stdout,p.stderr)
            print('REJECTED',m,flush=True)
    else:verify(load(),sys.argv[1] if len(sys.argv)>1 else None)
