"""Rational pair polygons with binary trace-norm pinching and Givens cuts."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import isqrt

from conditional import check_polar, polygon
from pairs import plus, variable_times

SLABS = 16
SCALE = 10**9


def linear(a, y, b, z):
    return tuple(a * yi + b * zi for yi, zi in zip(y, z))


def valid_interval(interval, constraints):
    lo, hi = interval
    for c, d in constraints:
        if d > 0:
            lo = max(lo, -c / d)
        elif d < 0:
            hi = min(hi, -c / d)
        elif c < 0:
            return None
        if lo > hi:
            return None
    return lo, hi


@lru_cache(maxsize=4096)
def cached_vertices(faces, interval):
    return tuple(vertices(faces,interval))


def vertices(faces, interval):
    """Enumerate intersections of two affine-in-x polygon boundaries."""
    for (a, b, c, d), (e, f, g, h) in combinations(faces, 2):
        det = a*f-b*e
        if not det:
            continue
        y = ((c*f-b*g)/det, (d*f-b*h)/det)
        z = ((a*g-c*e)/det, (a*h-d*e)/det)
        gaps = ((l-A*y[0]-B*z[0], r-A*y[1]-B*z[1]) for A, B, l, r in faces)
        ok = valid_interval(interval, gaps)
        if ok is not None:
            yield y, z, ok


def root_bound(x, upper):
    square = x.numerator*SCALE**2
    root = isqrt(square//x.denominator)
    if upper and root**2*x.denominator < square:
        root += 1
    return F(root,SCALE)


TILTS=tuple((F(k),F(d)) for k,d in (
    ('7/25','1/25'),('11/25','103/1000'),('3/5','1/5'),
    ('4/5','2/5'),('12/13','8/13'),('1','1'),
))
assert all(0<=k<=1 and 0<=d<=1 and k*k<=2*d-d*d for k,d in TILTS)


@lru_cache(maxsize=1024)
def gain_sectors(sl,sh,tl,th,u):
    """Represent the Givens gain by linear pieces on y/(y+z)."""
    terms=[(F(0),F(0))]
    for k,d in TILTS:
        root=root_bound(1-k*k+k*k*u*u,False)
        discount=min(k,d*u,k*k*u/(1+root))
        terms.extend((((k-discount)*sl,-(k+discount)*th),
                      (-(k+discount)*sh,(k-discount)*tl)))
    sectors=[]
    for a,b in terms:
        limits=valid_interval((F(0),F(1)),((b-e,a-c-b+e) for c,e in terms))
        if limits is not None:
            sectors.append((a,b,*limits))
    return tuple(sectors)


def face_list(c1, c2, r1, r2, v):
    def slope(c,d,r):
        return c*c/(c+d/r) if c else F(0)
    faces = [(-1,0,0,0), (0,-1,0,0), (1,0,1,-1), (0,1,1,-1),
             (1,0,c1,-slope(c1,c2,r1)), (0,1,c2,-slope(c2,c1,r2))]
    r=min(1,r1,r2)
    faces.extend((1,1,(1+r)*v*(1+t*t)/(2*t)+1-r,-(1+r)*v/(2*t)-1+r)
                 for t in map(F,('1/2','13/20','4/5','19/20')))
    return [tuple(map(F,face)) for face in faces]


def pinched_gain(base, one, two, charge, s, t, trace_box, c1, c2, v, xmax, collect=None, switched=None):
    sl, sh, tl, th = trace_box
    r1, r2 = sl/th, tl/sh

    def test(y, z, interval, A=0, B=0, switch_cuts=()):
        a,b=linear(A,y,B,z)
        poly=plus((1,base),(y[0],one),(y[1],variable_times(one)),
                  (z[0],two),(z[1],variable_times(two)),(charge/2,(0,a,b,0)))
        for theta,(a0,b0,c0,d0) in switch_cuts:
            ext=(c0-a0*y[0]-b0*z[0],d0-a0*y[1]-b0*z[1],0,0)
            poly=plus((1,poly),(theta,ext))
        cost=tuple(charge*c for c in linear(s,y,t,z))
        return check_polar(poly,cost,interval)

    pending=[]
    tested=0
    for y,z,(a,b) in polygon(c1,c2,r1,r2,v,F(1)):
        b=min(b,xmax)
        if a>b:
            continue
        tested+=1
        interval=(a,b)
        if not test(y,z,interval):
            pending.append(interval)
    if not pending:
        return tested

    k=(2+v)/3
    faces=face_list(c1,c2,r1,r2,v)
    cap1=v+k+(v-k)*r2
    cap2=v+k+(v-k)*r1
    h0=max(F(0),(sl-th)/(sl+th),(tl-sh)/(tl+sh))
    r=min(1,r1,r2)

    def certify_slab(left,right,depth):
        nonlocal tested
        umin=root_bound(1-right,False)
        umax=root_bound(1-left,True)
        tighter=faces+[(1+umin,-(1-umin)/r1,cap1,-cap1),
                       (-(1-umin)/r2,1+umin,cap2,-cap2)]
        q=v-left*k**2*h0**2/(2*v)
        assert q>0
        if h0 and left:
            tighter.extend((F(1),F(1),(1+r)*q*(1+tt*tt)/(2*tt)+1-r,-(1+r)*q/(2*tt)-1+r)
                           for tt in map(F,('1/2','13/20','4/5','19/20')))
        interval=(left,right)
        def clip(items):
            for y,z,(l,h) in items:
                h=min(h,xmax)
                if l<=h:
                    yield y,z,(l,h)
        available=list(clip(cached_vertices(tuple(tighter),interval)))
        tested+=len(available)
        if all(test(y,z,ip) for y,z,ip in available):
            return
        switch_options=[([],())]
        if switched:
            alpha,beta,theta_i,theta_j=switched
            w=1-2*beta
            low=(1-beta)*left-beta
            r_i = low*(tl if low>=0 else th)
            r_j = low*(sl if low>=0 else sh)
            C_i = (alpha-beta)*(sl-th if alpha>=beta else sh-tl)
            C_j = (alpha-beta)*(tl-sh if alpha>=beta else th-sl)
            switched_faces=[(theta_i,(w*sh,-r_i,C_i,-C_i)),
                            (theta_j,(-r_j,w*th,C_j,-C_j))]
            switched_faces=[(theta,face) for theta,face in switched_faces if theta]
            switch_options=[]
            for signs in product((1,-1),repeat=len(switched_faces)):
                sign_faces=[tuple(sign*c for c in face)
                            for sign,(theta,face) in zip(signs,switched_faces,strict=True)]
                charge_faces=[(theta,face) for sign,(theta,face) in zip(signs,switched_faces,strict=True)
                             if sign==1]
                switch_options.append((sign_faces,charge_faces))
        for A,B,lo,hi in gain_sectors(sl,sh,tl,th,umax):
            sector=tighter+[(lo-1,lo,0,0),(1-hi,-hi,0,0)]
            for sign_faces,charge_faces in switch_options:
                for y,z,ip in clip(cached_vertices(tuple(sector+sign_faces),interval)):
                    tested+=1
                    if not test(y,z,ip,A,B,charge_faces):
                        if depth < 5 and right > left:
                            middle=(left+right)/2
                            certify_slab(left,middle,depth+1)
                            certify_slab(middle,right,depth+1)
                            return
                        if collect is not None:
                            collect(y,z,ip,A,B)
                            return
                        raise ArithmeticError(f"pinched pair on x in {tuple(map(float,ip))} y={y}, z={z}")

    for j in range(SLABS):
        left,right=F(j,SLABS),F(j+1,SLABS)
        if left>xmax:
            break
        if any(max(left,a)<=min(right,b) for a,b in pending):
            certify_slab(left,right,0)
    return tested
