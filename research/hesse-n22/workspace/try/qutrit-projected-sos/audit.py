"""Cross-check the normal formula and the pair reduction with exact fixtures."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from weights import row,F
for i,j in G:
    N=normal(i,j)
    for k,l in G:
        v=N.c*G[k,l]+sum((G[k,a]*m*G[b,l] for (a,b),m in N.B.items()),P())
        assert v==(det if (k,l)==(i,j) else P())
print('all 81 cross product contractions passed')
# Fix X=e_1 and Y=(3,4,0)/5. Test the ordered formula against
# the pair expression for two independent costs on X-perp.
def mm(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def plus(*terms):return [[sum(t[i][j] for t in terms) for j in base] for i in base]
def scale(a,s):return [[s*x for x in r] for r in a]
def trace(a):return sum(a[i][i] for i in base)
def ray(v):return [[x*y for y in v] for x in v]
e=ray([1,0,0]);f=ray([F(3,5),F(4,5),0]);eye=[[int(i==j) for j in base] for i in base]
for n in range(4,10):
    t=read(n)[:29];x=F(9,25);p=F(1,7);q=F(1,10)
    L=plus(scale(plus(scale(eye,F(1,3)),scale(e,-p),scale(f,-q)),n-2),
           scale(plus(scale(eye,F(n,3)),scale(e,-1),scale(f,-1)),p+q-1))
    for k in (1,2):
        y=f[k][k];h=[trace(mm(u,L)) for u in (e,f,mm(e,f))]
        a=h+[y*b for b in h]+[L[k][k],2*mm(f,L)[k][k],2*mm(mm(f,e),L)[k][k]]
        u=a+[b*(2*x-1) for b in a]+[b*(2*x-1)**2 for b in a]
        u.extend([(1-p-q)*(x-F(n-3,3*(n-1))),(1-p-q)*(y-F(n,3*(n-1)))])
        for z in range(29):
            c=[int(i==z) for i in range(29)]
            assert row(n,c,F(0),p,q,x,y,F(1))[0]==q*(1-p)*u[z]
print('all 348 pair contraction tests passed')
def reject(data):
    try:verify(data,4)
    except AssertionError:return
    raise AssertionError('accepted damaged certificate')
for i in [0,29,30]:
    t=read(4);t[i]=-(10**18);reject(t)
print('rejected corrupted potential, margin and Gram pivot')
