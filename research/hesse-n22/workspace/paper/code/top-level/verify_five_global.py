"""Exact partial five-outcome coverage. A successful run prints OPEN."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import comb
import json, sys, zipfile
from pathlib import Path

if not __debug__: raise RuntimeError("Assertions must be enabled")
V=F('.79313')
U=F(74377460209,110940450000)
B=F('.82')
SMALL=F('.047')
MERGE=F(1,20000)
FLAG=F(1,10**7)

def small_trace():
    import gram
    # s=(1-t)^(-1/2)-1. Clear denominators with (1+s)^4 per entry.
    def vals(s,h):
        R=1+s
        t=1-1/R**2
        lam=V/B*(1-F('.856')*t)
        q=(1-V/U+lam*(B/U-1)*(1+h*(R**2-1)))/3
        weak=V*(1-h)/4
        strong=3*weak
        q+=t*(1/U-1)*(weak+strong)/3
        A=(q+(V/U-lam*B/U*R**2)*h)*R**4
        C=(V/U-lam*B/U*R)*R**4
        L=(q+(V/U-lam*B/U)*(1-h)-t*strong/U)*R**4
        outside=(q-t*weak/U)*R**4
        return A,outside,A*L-C*C*h*(1-h)
    limit=F('.0244')
    assert 1-1/(1+limit)**2>=SMALL
    for index,(ds,dh) in enumerate([(6,1),(6,1),(12,2)]):
        # All expressions after clearing have separate degrees at most these.
        basis_s=gram.binverse(ds);basis_h=gram.binverse(dh)
        def test(left,right,depth):
            samples=[[vals(left+(right-left)*i/ds,F(j,dh))[index] for j in range(dh+1)] for i in range(ds+1)]
            temp=[[sum(b*x[j] for b,x in zip(row,samples)) for j in range(dh+1)] for row in basis_s]
            controls=[[sum(b*x for b,x in zip(row,along)) for row in basis_h] for along in temp]
            z,h=F(2,7),F(3,11)
            assert vals(left+(right-left)*z,h)[index]==sum(
                controls[i][j]*comb(ds,i)*z**i*(1-z)**(ds-i)*comb(dh,j)*h**j*(1-h)**(dh-j)
                for i,j in product(range(ds+1),range(dh+1)))
            if min(map(min,controls))>0:return
            # The determinant may need splitting in the overlap variable.
            for row in controls:
                def positive(c,n):
                    if min(c)>0:return True
                    if n==0:return False
                    a=[];b=[]
                    while c:
                        a.append(c[0]);b.append(c[-1]);c=[(x+y)/2 for x,y in zip(c,c[1:])]
                    return positive(a,n-1) and positive(b[::-1],n-1)
                if not positive(row,12):break
            else:return
            assert depth<14
            mid=(left+right)/2;test(left,mid,depth+1);test(mid,right,depth+1)
        test(F(0),limit,0)
    assert 1-V/B+(V/B*F('.856')-(1+2*V)/3)*SMALL>0
    print("Every rank-one frame with smallest trace <= 0.047 passes.")

def other_pruners():
    from verify_directional import Interval
    e=Interval(MERGE).sqrt().hi
    # Principal eigenray lies between the input rays and the whitening
    # of the three unaffected rays changes their effects by <=mu/(1-mu).
    radius=max(e+2*MERGE,2*MERGE/(1-2*MERGE))/(1-2*MERGE)
    assert (2*V/U-1)*radius<(1-V/B)/3
    b=F('.81')
    assert (3*b/(2+b))**2 < F(3,4)
    h=FLAG/SMALL
    err=(Interval(h).sqrt().hi+h)/(1-h)+F('.006')/2
    assert (2*V/U-1)*max(FLAG,err)<(1-V/b)/3
    # Necessary phase resolutions, exact interval cosines for 4,6,8,12.
    root=lambda k:Interval(k).sqrt()
    cosines=[root(2)/2,root(3)/2,(2+root(2)).sqrt()/2,(2+root(3)).sqrt()/2]
    q=(1-V/F('.88'))/3
    margin=[q-V/(2*U)*(1-c) for c in cosines]
    assert all(x.hi<0 for x in margin[:3]) and margin[3].lo>0
    print("Pair collision and near-planar flag slab pass. At b=0.88 the 4,6,8 grids fail the proposed margin even at box radius zero.")

def flag_bounds():
    from verify_directional import Interval
    from master_ladder import check_tetra
    check_tetra()
    x=1/Interval(3).sqrt()
    h=(1-x*x).sqrt()
    k=3+x
    ell=2*k-2*h*h
    q=(ell-(ell*ell-4*k*k*x*x).sqrt())/(2*k*k)
    v=1-3*q
    s=(1-2*q).sqrt()
    assert q.lo>0 and (1-k*q).lo>0 and (s-v).lo>0
    assert v.lo>Qflag and v.hi<F(".79845220447137")
    # Approximate centering, polar orthogonalization, and out-of-plane error.
    t=FLAG
    e=F(".0000002")
    d=e+t
    m=2*d
    drift=m+Interval(6*m).sqrt().hi+m*m
    hmax=t/(F(1,2)-e)
    rel=2*(F(1,2)+e)*(Interval(hmax).sqrt().hi+hmax)+2*d+drift/2
    assert (2*V/U-1)*max(rel,t)<(1-V/Qflag)/3
    # In R^k the inflated-ball proof uses at most k+1 contacts.
    for n in (3,4):
        assert 2-F(2,n)==F(2*(n-1),n)
    w=Interval(F(2,3)).sqrt()
    s0=1/(1+1/Interval(2).sqrt())
    q0=(1-w)/(2+(1-w)/(1-s0))
    weak=1-3*q0
    lam=q0/(1-s0)
    assert weak.lo>F(".77465") and (1-2*q0-lam).lo>0
    assert (1-F(".77")/F(".77465"))/3>(2*F(".77")/U-1)*(Interval(FLAG/SMALL).sqrt().hi+FLAG/SMALL)/(1-FLAG/SMALL)
    # Generic rank-(2,1,1,1,1) small-effect pruner, uniform in its spectrum.
    tr=F('.007');lam=V/B;mass=(1+2*V)*tr/3
    assert (1-lam)/3 - V/U*tr/(1-tr) - (mass+(V/U-1)*tr/3)/(3-tr)>0
    assert 1-lam-mass>0
    print("Equal-trace sharp qubit flags: tetrahedral threshold is the exact class minimum; unequal-trace neighborhood passes.")

Qflag=F('.79845')

def flag_pair_obstruction():
    from verify_directional import Interval
    from five_partition import reduce_rows
    directions=[]
    for a,b in [(24066,45138),(142947,-68045),(-155494,134964),(-26622,-32916)]:
        L=10**10+a*a+b*b
        directions.append([F(200000*a,L),F(200000*b,L),F(10**10-a*a-b*b,L)])
    dets=[(-1)**k*reduce_rows(directions[:k]+directions[k+1:],True) for k in range(4)]
    p=[x/sum(dets) for x in dets]
    assert min(p)>0 and all(sum(w*n[j] for w,n in zip(p,directions))==0 for j in range(3))
    r=[F(x,10**8) for x in [53737725,15771059,16404962]]
    r.append(1-sum(r))
    k=[F(x,10**8) for x in [38106955,-6716502,-6988656]]
    k.append(-sum(x*y for x,y in zip(k,p))/p[-1])
    v=F('.79312');q=(1-v)/3;s=Interval(1-2*q).sqrt()
    for i,j in combinations(range(4),2):
        dot=sum(a*b for a,b in zip(directions[i],directions[j]))
        h=Interval((1-dot)/2).sqrt();x=Interval((1+dot)/2).sqrt()
        R=r[i]+r[j]
        diff=(h*h*R**2+x*x*(r[i]-r[j])**2).sqrt()
        assert (s*diff).hi<v*R
        for sign in [-1,1]:
            assert (s*h*R+sign*q*((k[i]+k[j])/(2*x)+x*R)).hi<v*R
    print("Two restricted tilted-pair tests have a strict feasible obstruction.")

def rank_obstruction():
    # Columns of the supported-operator system in Herm(3); off-diagonal
    # coordinates are (Re12,Im12,Re13,Im13,Re23,Im23), following diagonals.
    # All entries are Gaussian integers of magnitude <=1 (exact in complex).
    vecs=[[0,0,1],[1,0,1],[1j,0,1],[0,1,1]]
    cols=[[int(k==i) for k in range(9)] for i in (0,1,3,4)]
    for z in vecs:
        c=[int(abs(a)**2) for a in z]
        for i,j in combinations(range(3),2):
            t=z[i]*complex(z[j]).conjugate();c.extend([int(t.real),int(t.imag)])
        cols.append(c)
    m=[[F(x) for x in col] for col in cols]
    r=0
    for j in range(9):
        k=next((k for k in range(r,len(m)) if m[k][j]),None)
        if k is None:continue
        m[r],m[k]=m[k],m[r];m[r]=[x/m[r][j] for x in m[r]]
        for k in range(r+1,len(m)):m[k]=[x-m[k][j]*y for x,y in zip(m[k],m[r])]
        r+=1
    assert r==8
    print("Extremal (2,1,1,1,1) example: supported Hermitian rank = 8.")

def run():
    import gram,verify_wall4,low_cover
    from verify_mixed import repeat_gain
    gram.boxcheck=verify_wall4.checked_box
    gram.verify()
    assert repeat_gain()[3]==U
    low_cover.verify_cover(3)
    rank_obstruction();small_trace();other_pruners();flag_bounds()
    import five_pinch
    five_pinch.verify()
    flag_pair_obstruction()
    from five_partition import verify_partition
    verify_partition()
    print("OPEN: surviving rank-one cells and mixed-rank extremals.")
if __name__=='__main__':run()
