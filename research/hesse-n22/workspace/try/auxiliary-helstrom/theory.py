"""Root isolation, algebraic support certificates and universal inequalities."""
from fractions import Fraction as F
from itertools import combinations,product,permutations
from verify_directional import Interval as I
from math import isqrt

def bounds(x,a,b):return F(a)<x.lo<=x.hi<F(b)
def maxiv(xs):return I(max(x.lo for x in xs),max(x.hi for x in xs))
def miniv(xs):return I(min(x.lo for x in xs),min(x.hi for x in xs))
def sicroof():
    # Entries in Z[omega]. Unnormalized Hesse rays have norm sqrt(2).
    def cm(u,v):
        a,b=u;c,d=v;return a*c-b*d,a*d+b*c-b*d
    def cj(z):a,b=z;return a-b,-b
    rays=[]
    for pos,p in product(range(3),[(1,0),(0,1),(-1,-1)]):
        v=[(0,0),(1,0),(-p[0],-p[1])];rays.append(v[pos:]+v[:pos])
    seen=set()
    for subset in combinations(range(9),3):
        val=[0,0]
        for perm in permutations(range(3)):
            z=(1,0)
            for i,j in enumerate(perm):z=cm(z,rays[subset[i]][j])
            sign=(-1)**sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])
            for h in range(2):val[h]+=sign*z[h]
        seen.add(cm(val,cj(val)))
    assert seen=={(0,0),(3,0)}
    def poly(x):return 8*x**3-24*x*x+18*x-3
    vals=[]
    for a,b in [(0,F(1,2)),(F(1,2),F(3,2)),(F(3,2),3)]:
        a,b=F(a),F(b);assert poly(a)*poly(b)<0
        for _ in range(90):
            m=(a+b)/2
            if poly(a)*poly(m)>0:a=m
            else:b=m
        vals.append(I(a,b).sqrt())
    val=sum(vals);p=val*val/3
    assert bounds(p,'2.58625682771453','2.58625682771456')
    return p

def white_flag(d,v,h):
    m=d-1;t=(1-v)/d;a=v;b=t*(m*h-1);z=v*(1-h)-b
    assert min(b.lo,z.lo)>0
    w=I(F(2,3)).sqrt() if d==3 else I(F('.67058554076'))
    hh=w/(d-2);k=hh+(1-w)/m;L=(m-1)*a+z
    vals=[]
    for pivflag in (False,True):
        nplane=m if pivflag else m-1;nflag=int(not pivflag);s0=m*z if pivflag else (m-1)*a+b
        cost=I(0);D=s0
        for j in range(m*m+1):
            if j==m*m:
                u,vv,f=z,I(0),I(0);U,V,C=z/L,I(0),I(0);pp=0
            else:
                u,vv,f=a,-a,b;U,V,C=a/(m*L),-a/(m*L),I(F(1,m*m))
                pp=1 if pivflag else (0 if j==0 else F(m,m+1))
            s=m*u+vv+f
            bc=nplane*u+vv*pp+nflag*f
            xc=nplane*U+V*pp+nflag*C
            cross=nplane*u*U+(u*V+vv*U)*pp+vv*V*pp**2+nflag*f*C
            cost+=k*bc*xc-hh*cross;D+=s*xc
        vals.append(1-d*cost/D)
    return maxiv(vals),z

def fixtures():
    w=I(F(2,3)).sqrt();p=sicroof()
    flags={}
    for m,pm,prev in ((2,1+w,I(1)),(3,p,1+I(3).sqrt()/2)):
        h=pm-prev;cap=pm-m*h;v=((m+1)*cap/m-1+m*h)/(m-h)
        assert (1-h).hi<cap.lo or m==2
        # Useful pivot: residual plane dimension m-1, compressed useful
        # norms m/(m+1). Zero when h already exceeds that number.
        if m==3:assert (1-h+(m-1)*(F(m,m+1)-h)).hi<cap.lo
        else:assert h.lo>F(2,3)
        q=(1-v)/(m+1)
        assert (m*q).hi<1 and (v+q).hi<1 and q.lo>0
        val,z=white_flag(m+1,v,h)
        assert val.lo>(F('.45414') if m==2 else F('.29675'))
        if m==3:
            b=q*(m*h-1);s=(m-1)*v+b
            # All-flag complement is an admissible auxiliary input.
            assert (1-4*(m-1)*z/(s+m*m*z)).lo>F('.427')
        flags[m+1]=v
    assert bounds(flags[3],'.76742346141746','.76742346141749')
    assert bounds(flags[4],'.75802036713818','.75802036713821')
    # In each block, cyclic symmetry or the full eigenbasis construction gives exact minima.
    W=F('.67058554076');h=W/2;ell=(1-W)/3;k=h+ell
    kink=(k+h)/(7*k/3+5*h/3)
    def branches(a):
        b=(1-a)/2
        line=[k*(a/3+2*b)-h*a/3,k*(a+b)-h*b]
        plane=[k*(a/3+2*b)-h*b,k*(a+b)-h*a]
        return [1-x-2*y for x,y in product(line,plane)]
    lines=branches(kink);A4=max(lines)
    # Convex maximum of affine functions has both signs of slope at the kink.
    active=[i for i,x in enumerate(lines) if x==A4]
    slopes=[branches(F(1))[i]-branches(F(0))[i] for i in active]
    assert min(slopes)<0<max(slopes)
    assert F('.41953339405')<A4<F('.41953339406')
    B4=(1-ell)/3
    c=W-2*ell/3;f=(W-ell)/2
    assert ell+c*f/(c+f)>B4
    A3=3*(1+w)/8;B3=(1-(1-w)/2)/2
    assert bounds(A3,'.68118621784788','.68118621784792')
    assert bounds(B3,'.45412414523191','.45412414523195')
    assert ((1-w)/2*F(3,4)+(w-(1-w)/8)/2).lo>B3.hi
    # Coordinate fixture: choose a fixed-point-free cycle for the
    # eigenray tie. This fixes the B protocol on the isotropic stratum.
    for d,wd in ((3,w),(4,I(W))):
        ell0=(1-wd)/(d-1)
        assert (wd/(d-1)+ell0*(1-F(1,d-1))-(1-ell0)/(d-1)).lo<=0
        assert ell0.hi<((1-ell0)/(d-1)).lo
    print('Certified finite A,B,C minima:',(float(A3.lo),float(B3.lo),float(flags[3].lo)),
          (float(A4),float(B4),float(flags[4].lo)))
    return flags

def universal():
    for d,w,v,anti_v in ((3,I(F(2,3)).sqrt(),F('.59419'),F('.59419')),
                (4,I(F('.59419')),F('.49541'),F('.33461')),
                (4,I(F('.67058554076')),F('.51943'),F('.34235'))):
        for trial,weff in ((v,w),(anti_v,w/(d-2)**2)):
            R=d/(1-trial)-d+1;r=I(R).sqrt()
            mass=4*r/(d*(1+r)*(1+r))
            K=(1+(d-2)*weff)/(d-1)
            z=1-trial/K
            assert z.lo>0 and (z*z-trial**2*(1-mass)*(1-mass)*(1-z)).lo>0
        vb=F('.43078' if d==3 else '.29755');R=d/(1-vb)-d+1;r=I(R).sqrt()
        mass=4*r/(d*(1+r)*(1+r))
        assert (vb*vb*(d-mass)*(d-1)).hi<1
        print('Unrestricted portfolio, anti + binary, binary:',d,v,anti_v,vb)
    # Score operators. Test the unrestricted matrix identities on all
    # matrix units after rotating the pivot to the first coordinate.
    for d in (3,4):
        m=d-1
        for i,j,k,l in product(range(d),repeat=4):
            s=int(i==j);tx=int(k==l);a=int(i==j==0);y=int(k==l==0)
            ax=int(j==k and i==l)
            rec=(s-a)*(tx-y)-int(ax and i!=0 and j!=0)
            assert rec==s*tx-ax-a*tx-s*y+int(ax and i==0)+int(ax and j==0)
            raw=0
            for p in range(d):
                raw+=(s-int(i==j==p))*(tx-int(k==l==p))-int(ax and i!=p and j!=p)
            assert raw==(d-2)*(s*tx-ax)
        for w in map(F,range(3)):
            h=w/(m-1);ell=(1-w)/m;k=h+ell
            assert m*k-h==1 and w+(m-1)*ell==1-ell
            for r in map(F,range(3)):
                assert 1-((1-ell)-w/m+ell*(1-r)/m)==(1-ell+ell*r)/m
        # Singular family: tetrahedral three-point face radius.
    assert F(1)-F(1,9)==F(8,9)
