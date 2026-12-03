"""Global sufficient five-ray inequalities and exact shape-volume audit at v=3/4."""
from fractions import Fraction as F
from pathlib import Path
import itertools,sys
from math import comb
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'verify_five_global.pyz'))
import gram
import five_partition as partition
v,u,b=F(3,4),F('.708'),F('.82')
cut=F('.13')
# A common angular threshold for the pinched reference with a .793253 simulator.
alpha=F('.72');h=F('.793253')
diag=(1-alpha-(v-alpha*h)/u)/3
k=(v-alpha*h)/u
flag=F(9,4000)
assert diag>0 and k>0 and diag*(diag+k)>flag*((v/u)**2-k*k)
# Physical radicands: pinching overlap z obeys z(1-z)<=z<= (1-cmax)/cmin.
assert F(1,50000)<flag*F('.49')
def vals(s,z):
    R=1+s;t=1-1/R**2
    lam=v/b*(1-F('.90')*t)
    weak=v*(1-z)/4;strong=3*weak
    q=(1-v/u+lam*(b/u-1)*(1+z*(R**2-1))+t*(1/u-1)*(weak+strong))/3
    a=(q+(v/u-lam*b/u*R**2)*z)*R**4
    j=(q+(v/u-lam*b/u)*(1-z)-t*strong/u)*R**4
    off=(v/u-lam*b/u*R)*R**4
    return a,(q-t*weak/u)*R**4,a*j-off**2*z*(1-z)
def certify_small():
    limit=F('.073')
    assert 1-1/(1+limit)**2>=cut
    assert min(1-v/b+(v/b*F('.90')-(1+2*v)/3)*t for t in (0,cut))>0
    for p,(n,m) in enumerate([(6,1),(6,1),(12,2)]):
        A,C=gram.binverse(n),gram.binverse(m)
        for i,j in itertools.product(range(4),range(8)):
            f=lambda x,y:vals(limit*(i+x)/4,(j+y)/8)[p]
            grid=[[f(F(l,n),F(k,m)) for k in range(m+1)] for l in range(n+1)]
            tmp=[[sum(a*row[k] for a,row in zip(ar,grid)) for k in range(m+1)] for ar in A]
            controls=[[sum(c*t for c,t in zip(cr,row)) for cr in C] for row in tmp]
            assert min(map(min,controls))>0,(p,i,j)
            x,y=F(2,7),F(3,11)
            assert f(x,y)==sum(controls[l][k]*comb(n,l)*x**l*(1-x)**(n-l)*comb(m,k)*y**k*(1-y)**(m-k) for l,k in itertools.product(range(n+1),range(m+1)))
certify_small()
delta=F(1,1800);radius=(F(1,42)+2*delta)/(1-2*delta)
assert F(1,42)**2>=delta and (2*v/u-1)*radius<(1-v/b)/3
print('EXACT_CUTS',cut,flag,delta)
if 'volume' in sys.argv:
    archived=partition.inequalities
    def conditions(cut,collision=True):
        H=archived(cut,False)
        if not collision:return H
        # The two original collision facets replace the old delta by the certified one.
        for ix,L in enumerate((F(1,2),cut)):
            a=list(archived(cut,True)[-2+ix]);a[0]-=L*(delta-F(1,20000));H.append(tuple(a))
        # keep 1-cmax >= flag*cmin, with b1=1-cmax and cmin=sum(b1..b4)-1
        H.append((flag,1-flag,-flag,-flag,-flag,F(0),F(0)))
        return H
    partition.inequalities=conditions
    volume=partition.poly_volume(cut)
    assert 0<volume<F(1,4320)
    old=F(24526778360043509999316593848866186239927152859,106168320000000000000000000000000000000000000000000)-F(1,8388608**6)
    # The previously certified dyadic interior cell remains strictly inside both residual polytopes.
    center=[1117296,1479096,3891522,4476084,1237964,3986227];N=8388608
    for x in itertools.product(*[(F(j,N),F(j+1,N)) for j in center]):
        assert all(h[0]+sum(a*b for a,b in zip(h[1:],x))>0 for h in conditions(cut))
    interior=[3875846,4203293,7405904,8415480,1840754,8644384];M=16777216
    assert (interior[0]+1)*N<center[0]*M or (center[0]+1)*M<interior[0]*N
    for x in itertools.product(*[(F(j,M),F(j+1,M)) for j in interior]):
        assert all(h[0]+sum(a*b for a,b in zip(h[1:],x))>0 for h in conditions(cut))
    remaining=volume-F(1,N**6)-F(1,M**6)
    witness=tuple(map(F,['.33','.36','.40','.43','.48','.51']))
    assert all(h[0]+sum(a*b for a,b in zip(h[1:],witness))>0 for h in conditions(cut))
    assert all(not F(js[0],den)<=witness[0]<=F(js[0]+1,den) for js,den in [(center,N),(interior,M)])
    print('EXACT_REMAINING_VOLUME',remaining)
    print('FLOAT_FRACTION_OLD_REMAINING',float(remaining/old),'fraction of starting domain',float(remaining*4320))
