"""Exact path-orbit certificate. No numerical packages."""
import sys,json,math,gzip
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import regions as cells
assert __debug__
V=Q(15969,20000)
assert V==Q('.79845')
T=3+6*V
assert T>6 and T*(T-6)**2>24
def sqrt_down(x):
    assert x>=0
    z=10**14
    r=math.isqrt(x.numerator*z*z//x.denominator)
    assert r*r*x.denominator<=x.numerator*z*z<(r+1)**2*x.denominator
    return Q(r,z)
def amplitude(g,p):
    if g==0:return Q(0)
    if g==1:return sqrt_down(p[0]*p[1])
    if g==3:return Q(1)
    assert g==2
    a,b,c=(1-x for x in p)
    if 3*a*b>=c:return sqrt_down(a*b+c)
    return (sqrt_down(a*b)+sqrt_down(3*c))/2
@lru_cache(None)
def rule(z):
    assert len(z)==9 and all(type(n)==int for n in z)
    g,h,k,*nums=z
    assert min(g,h)>=0 and g+h<=3 and k>0
    p=[Q(t,k) for t in nums[:3]];q=[Q(t,k) for t in nums[3:]]
    assert min(p+q)>=0 and all(x+y<=1 for x,y in zip(p,q))
    assert sum(p)==g and sum(q)==h
    if g==h==1:
        s=[x*y for x,y in zip(p,q)]
        assert sum(s)**2>=2*sum(x*x for x in s)
    return (Q(1),*p,*q,amplitude(g,p),amplitude(h,q[::-1]))
def system(params,items):
    b,t,u,d,c,e=params
    assert items.count(-1)==1 and 1<=len(items)<=9
    base=(Q(1),*([(b+t)/3]*3),*([(u+d)/3]*3),Q(0),Q(0))
    line=(Q(1),b,t,Q(0),Q(0),u,d,c,e)
    inc=tuple(x-y for x,y in zip(base,line))
    neg=(-3,-2)
    cols=[]
    for z in items:
        if type(z)==list:cols.append(rule(tuple(z)))
        elif type(z)==int and z==-1:cols.append(inc)
        else:
            assert type(z)==int and z in neg
            cols.append(tuple(Q(-int(i==10+z)) for i in range(9)))
    return cols,base
def solve(cols,base):
    n=len(cols)
    rows=[]
    for r in zip(*cols,base):
        m=math.lcm(*(x.denominator for x in r))
        rows.append([x.numerator*(m//x.denominator) for x in r])
    den=1
    for j in range(n):
        k=next(i for i in range(j,9) if rows[i][j])
        rows[k],rows[j]=rows[j],rows[k]
        head=rows[j];pivot=head[j]
        for i in range(j+1,9):
            c=rows[i]
            for k in range(j+1,n+1):
                c[k],rem=divmod(c[k]*pivot-c[j]*head[k],den)
                assert rem==0
            c[j]=0
        den=pivot
    assert all(r[-1]==0 for r in rows[n:])
    z=[Q(0)]*n
    for j in reversed(range(n)):
        z[j]=(Q(rows[j][-1])-sum(rows[j][k]*z[k] for k in range(j+1,n)))/rows[j][j]
    assert all(sum(x*w for x,w in zip(r,z))==b for r,b in zip(zip(*cols),base))
    return z
def verify(params,items):
    C,right=system(params,items)
    q=solve(C,right)
    assert min(q)>=0,min(q)
    v=q[items.index(-1)]
    assert v>=V,v
    return v
def check(path):
    reader=gzip.open if str(path).endswith(".gz") else open
    with reader(path,'rt') as f:data=json.load(f)
    seq=data['roots']
    assert len(seq)>=2 and all(type(t)==int and t>0 for t in seq)
    for case in ('end','mid'):
        pts=cells.vertices(case,seq)
        assert len(pts)==len(data[case]) and len(pts)>0
        lower=Q(1)
        for j,((x,y),ids) in enumerate(zip(pts,data[case])):
            try:val=verify(cells.envelope(case,seq,x,y),ids)
            except Exception:
                print('rejected',case,j,x,y)
                raise
            if val<lower:lower=val;arg=(x,y)
        print(case,'vertices',len(pts),'floor at 1e-10',int(lower*10**10),'at',*arg,flush=True)
    print('PASS visibility',V,'templates',rule.cache_info().currsize)
if __name__=="__main__":
    check(sys.argv[1] if len(sys.argv)>1 else 'cert.json.gz')
