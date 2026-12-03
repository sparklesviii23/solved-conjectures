"""Standalone replay helpers. Integer matrices use real/imaginary pairs."""
from fractions import Fraction as F
from itertools import product, permutations
from math import isqrt
import gzip,json
from verify_directional import Interval as I
from geometry import geometry, eye_diff,adj,mm,project
from replay_h2 import norm,pd,add,sub,conj,mul,times,total
import check_frames as frames
old_error=frames.basis_err

def profile_error(U,tag,f,tr,ef,L):
    i,h=tag[:2];d=len(U);assert 0<=i<len(f) and 1<=h<d
    eta=F(norm(eye_diff(mm(adj(U),U),L*L)),L*L);assert eta<F(1,1000)
    # Exact polar correction moves U in norm by at most eta.
    # The archived rounded frame column moves by at most ef, before normalizing.
    length=I(F(tr[i],L**2)).sqrt();assert length.lo>ef
    drift=eta+4*ef/length.lo
    mags=[]
    for col in zip(*U):
        a,b=total(mul(conj(t),s) for t,s in zip(f[i],col))
        mags.append(I(F(a*a+b*b,L**2*tr[i])).sqrt())
    diff=sum(max(abs(m.lo-mags[1].hi),abs(m.hi-mags[1].lo)) for m in mags[1:h+1])+sum(m.hi for m in mags[h+1:])+2*d*drift
    # Set magnitudes 1..h equal, zero unused entries, normalize, and rotate.
    return 3*eta+8*diff
def dispatch(U,kind,ix,f,E,tr,ef,L,upper=False):
    if kind=='t':return profile_error(U,ix,f,tr,ef,L)
    return old_error(U,kind,ix,f,E,tr,ef,L,upper)
def frame_check(rec):
    for tag,*_ in rec['union']['mix']:
        if tag[0]=='t':tag[:]=['t',tag[1:3]]
    frames.basis_err=dispatch
    return frames.lower(rec,'union',geometry(rec))

def cost_entries(a):
    # Integer midpoints for each A_j with per-entry component error <= 1/L.
    L=10**8;oo=I(1);zz=I(0);w=I(3).sqrt()/2
    phases=[(oo,zz),(-oo/2,-w),(-oo/2,w)];A=[]
    for j in range(8):
        k=j%4;own=j//4;v=[]
        for i in range(4):
            row=[]
            for l in range(4):
                if i//2!=l//2:x,y=zz,zz
                elif i//2!=own:x,y=(1-a)*int(i==l)/2,zz
                elif i==l:x,y=a*(int(i%2==1) if k==0 else F(2-i%2,3)),zz
                elif k==0:x,y=zz,zz
                else:
                    x,y=[-a*I(2).sqrt()*z/3 for z in phases[k-1]]
                    if i>l:y=-y
                def rnd(t):
                    z=(t.lo*L+F(1,2))//1
                    assert z-1<=t.lo*L<=t.hi*L<=z+1
                    return z
                row.append((rnd(x),rnd(y)))
            v.append(row)
        A.append(v)
    return A

def orbits(h):
    even=[g for g in permutations(range(4)) if sum(a>b for i,a in enumerate(g) for b in g[i+1:])%2==0]
    def reduce(v):
        own=min(tuple(g[a] if a<4 else -1 for a in v) for g in even if g[0]==0)
        opp=min(tuple(g[a-4]+4 if a>=4 else -1 for a in v) for g in even)
        return tuple(max(a,b) for a,b in zip(own,opp))
    reps={reduce(v) for v in product(range(8),repeat=4)}
    return {min(reduce((v[0],)+u+w) for u in permutations(v[1:1+h]) for w in permutations(v[1+h:])) for v in reps}
def kink(p,q):
    B=F(2,3);r=I(F(8,9)).sqrt()
    def evaluate(z):
        D=B*B*(1-z)*(1-z)+4*B*z
        f=(B+(2-B)*z-D.sqrt())/2+(p*z.sqrt()-q)*(p*z.sqrt()-q)
        slope=(2-B-(-2*B*B*(1-z)+4*B)/(2*D.sqrt()))/2+p*p-p*q/z.sqrt()
        return f,slope,f-(1-r)+(F(1,2)-z)*slope
    lo,hi=F('.92'),F('.94')
    assert evaluate(I(lo))[2].lo>0>evaluate(I(hi))[2].hi
    for _ in range(53):
        mid=(lo+hi)/2;g=evaluate(I(mid))[2]
        if g.lo>0:lo=mid
        else:
            assert g.hi<0
            hi=mid
    z=I(lo,hi);f,slope,_=evaluate(z)
    a=1/(1+slope);b=(1-a)/2;cost=b+a*(1-r)
    assert (p*z.sqrt()-q).lo>0 and (f-(1-z)).lo>0 and (1-r-F(1,2)).hi<0
    assert (2*b-a*(1-r+F(1,3))/2).lo>0
    assert F('.77365820062490')<(1-cost).lo<=(1-cost).hi<F('.77365820062492')
    # sqrt(D) is strictly concave since 4AC-B^2 is negative.
    assert 4*B**4-(4*B-2*B*B)**2<0
    return a,cost

def planes(z):
    data=json.loads(gzip.decompress(z.read('roof.gz')))
    L=10**8;x=1/I(3).sqrt();p=((1+x)/2).sqrt();q=((1-x)/2).sqrt()
    c=(2*p*q+(4*p*p*q*q-(1+2*p*p)*(2*q*q-1)).sqrt())/(1+2*p*p)
    v=c*c;a0=c/((1+2*p*p)*c-2*p*q)
    assert F('.78558330492977')<v.lo<=v.hi<F('.78558330492980')
    # Tangent minorant on a pair plane.
    b=(1-a0)/2;den=a0*p*p-b;yp=a0*q*q-(a0*p*q)*(a0*p*q)/den
    assert den.lo>0 and (b-yp).lo>0 and c.lo>0 and c.hi<1
    ak,ck=kink(p,q)
    bk=(1-ak)/2;dk=ak*p*p-bk;cs=ak*p*q/dk
    yk=ak*q*q-(ak*p*q)*(ak*p*q)/dk
    U=2*(bk+yk);fixed=1-U
    assert dk.lo>0 and 0<cs.lo<cs.hi<1 and (bk-yk).lo>0 and (ak-bk).lo>0
    assert min((2*bk).lo,ck.lo,(2*bk+yk).lo)>U.hi
    assert F('.78631534898194')<fixed.lo<=fixed.hi<F('.78631534898197')
    print('Unrestricted contact visibility at the restricted exposing tuple (.78631534898194,.78631534898197)')
    checked=set()
    for h in range(4):
        a=a0 if h==0 else ak
        A=cost_entries(a)
        for lab in orbits(h):
            key=str(h)+''.join(map(str,lab));T,Y=data[key];checked.add(key)
            assert all(tuple(B[i][j])==conj(B[j][i]) for B in (T,Y) for i,j in product(range(4),repeat=2))
            pair=(len(set(lab))==4 and sum(i<4 for i in lab)==2)
            if h==0 and pair:continue
            if h and sum(i<4 for i in lab) in (1,3):continue
            if h==1 and pair and set(lab[:2])<=set(range(4)) and 0 in lab[:2]:continue
            indices=[[i] for i in range(16)] if h==0 else [[0],list(range(1,1+h)),*[[i] for i in range(4,16)]]
            # Shift Y down by 30 units; the input cost operator uncertainty is <=8 units.
            def entry(k,j):
                i,s=divmod(k,4);l,t=divmod(j,4)
                val=A[lab[s]][i][l] if s==t else (0,0)
                if i==l:val=sub(val,T[s][t])
                if s==t:val=sub(val,Y[i][l])
                return add(val,((22 if h==0 else 992)*(k==j),0))
            M=[[total(entry(k,j) for k in S for j in R) for R in indices] for S in indices]
            pd(M,0)
            low=F(sum(B[i][i][0] for B in (T,Y) for i in range(4))-(120 if h==0 else 4000),L)
            assert low>(1-v.lo if h==0 else ck.hi),(key,low)
    assert set(data)==checked
    # All block polars and optimal binary measurements admit block bases.
    a=ak;b=(1-a)/2
    assert (2*a*(1-I(F(2,3)).sqrt())).lo>ck.hi and (b-a*(1-I(F(2,3)).sqrt())).lo>0
    print('Two tetrahedra: exact restricted kink (.77365820062490,.77365820062492); unrestricted (.78558330492977,.78558330492980)')

def tuple_frames(rows,certs,limit=None):
    assert len(rows)==len(certs)
    for nr,(r,proof) in enumerate(zip(rows,certs)):
        if limit and nr>=limit:break
        assert proof is not None,nr
        f=r['f'];d=len(f[0])
        rec=dict(name='tuple-primal',frame=[[[z[c] for z in v] for v in f] for c in (0,1)],scale=10**15,union=proof)
        assert frame_check(rec)>F('.793129' if d==3 else '.782331'),nr
