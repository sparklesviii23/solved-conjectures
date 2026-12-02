from fractions import Fraction as Q
from math import comb
def det(m):
    m=[r[:] for r in m];n=len(m);v=Q(1)
    for k in range(n):
        i=next((i for i in range(k,n) if m[i][k]),None)
        if i is None:return Q(0)
        if i!=k:m[i],m[k]=m[k],m[i];v=-v
        x=m[k][k];v*=x
        for i in range(k+1,n):
            c=m[i][k]/x
            for j in range(k+1,n):m[i][j]-=c*m[k][j]
    return v
def mul(a,b):
    v=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return v
def solve(m,b):
    a=[r[:]+[x] for r,x in zip(m,b)];n=len(a)
    for k in range(n):
        i=next(i for i in range(k,n) if a[i][k]);a[k],a[i]=a[i],a[k]
        u=a[k][k];a[k]=[x/u for x in a[k]]
        for i in range(n):
            if i!=k:
                x=a[i][k];a[i]=[y-x*z for y,z in zip(a[i],a[k])]
    return [r[-1] for r in a]
n=0
for M in range(1,7):
    for run in range(1,5):
        x=[Q(j+run,2*M+run+1) for j in range(1,M+1)]
        p=[Q(j,sum(range(1,M+1))) for j in range(1,M+1)]
        s=[sum(w*z**d for w,z in zip(p,x)) for d in range(2*M)]
        H=[[s[i+j] for j in range(M)] for i in range(M)]
        assert det(H)>0
        C=[Q(1)]
        for z in x:C=mul(C,[-z,Q(1)])
        assert solve(H,[-s[i+M] for i in range(M)])==C[:-1]
        for r in range(1,5):
            mat=[[Q(comb(k,j))*z**(k-j) if k>=j else Q(0) for k in range(M*r)] for z in x for j in range(r)]
            rhs=[(-1)**j*Q(comb(2+j-1,j))*z**(-2-j) for z in x for j in range(r)]
            f=solve(mat,rhs)
            assert all(sum(a*b for a,b in zip(row,f))==val for row,val in zip(mat,rhs))
            n+=1
print(f'PASS {n} exact coalescent Hermite jets and 24 guarded Hankel reconstructions')
