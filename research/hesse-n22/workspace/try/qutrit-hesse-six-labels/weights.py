from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from polar import *
prime=1009;root=294
assert all(prime%i for i in range(2,32))and (root*(root-6)**2-24)%prime==0
def val(c):
    a,b,d=c
    return (a+root*(b+d*root))%prime
def pivots(rows):
    known={}
    for i,r in enumerate(rows):
        v=list(map(val,r))
        for j,q in known.items():
            a=v[j]
            if a:v=[(x-a*y)%prime for x,y in zip(v,q)]
        if any(v):
            j=next(j for j,a in enumerate(v)if a)
            t=pow(v[j],-1,prime)
            known[j]=[(t*x)%prime for x in v]
            yield i
def equations(S,J,C):
    for i in S:
        for j in range(9):yield [C[g][i][j]if i in g else Z for g in J]
def choose(S,C):
    return [g for g in C if set(g)<=set(S)]
def stationarity(S,J,E):
    for t in J:
        for row in E[t]:
            for part in ('x','y'):
                yield [getattr(row[i][k],part)if i in row else Z for i in S for k in range(4)]
def solve(A):
    n=len(A)
    assert all(len(q)==n+1 for q in A)
    prev=1
    for i in range(n):
        j=next(j for j in range(i,n)if A[j][i])
        A[i],A[j]=A[j],A[i]
        p=A[i][i]
        for j in range(i+1,n):
            x=A[j][i]
            for k in range(i+1,n+1):
                u,r=divmod(p*A[j][k]-x*A[i][k],prev)
                assert r==0
                A[j][k]=u
        prev=p
    v=[F(0)]*n
    for i in reversed(range(n)):
        v[i]=(F(A[i][n])-sum(A[i][k]*v[k]for k in range(i+1,n)))/A[i][i]
    return v
base=(0,1,2,3,4,6)
def calc():
    C,E,_,_=tables()
    J=choose(base,C)
    M=[[O.x]*len(J),*equations(base,J,C)]
    L=list(pivots(M));assert len(L)==len(J)
    target=[O.x,Z,Z]
    B=[]
    for i in L:
        data=[mul(c,e) for c in M[i] for e in [(1,0,0),(0,1,0),(0,0,1)]]
        for k,r in enumerate(zip(*data)):B.append([*r,int(i==0 and k==0)])
    q=solve(B)
    weights={g:tuple(q[3*i:3*i+3])for i,g in enumerate(J)}
    return weights
if __name__=="__main__":
    C,E,K,d=tables()
    S=base
    J=choose(S,C)
    print("ranks",len(list(pivots(equations(S,J,C)))),len(list(pivots(stationarity(S,J,E)))))
    W=calc()
    for k,v in W.items():print(k," ".join(str(a)for a in v),float(interval(v)[0]))
