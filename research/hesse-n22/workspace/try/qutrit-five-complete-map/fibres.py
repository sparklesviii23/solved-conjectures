"""Exact ternary blocks, angular interpolation and interval-certified spatial boxes."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from chart import rows, phases
from enclose import I, interval, upper_root
from recycle import V

TRIPLES=tuple(combinations_with_replacement(range(5),3))
PAIRS=tuple(combinations(range(3),2))
U=F(177,250)
W=F(163,200)
GAMMA=F(193,200)
SLOT=10**9
def positive(A):
    a,b,c,x,y,z,t,h,k=A
    return (a>0 and a*b>x*x+y*y and
            a*b*c+2*((x*h-y*k)*z+(x*k+y*h)*t)>a*(h*h+k*k)+b*(z*z+t*t)+c*(x*x+y*y))
def aggregate(groups):
    mats=[[0]*9 for i in range(5)]
    mass=0
    for g,m,first,second in groups:
        assert all(type(v) is int for v in (g,m,*first,*second))
        assert 0<=g<35 and m>0 and len(first)==len(second)==8
        A,B=([x,y,SLOT-x-y,*o] for x,y,*o in (first,second))
        C=[int(k<3)*SLOT-u-v for k,(u,v) in enumerate(zip(A,B))]
        for label,vec in zip(TRIPLES[g],(A,B,C)):
            assert positive(vec),'indefinite ternary slot'
            mats[label]=[a+m*v for a,v in zip(mats[label],vec)]
        mass+=m
    assert mass>0
    return [[I.box(F(x,mass*SLOT)) for x in mat] for mat in mats]
def coordinates(a,b,phase):
    re,im=phase
    vec=[(t+re*h,im*h) for t,h in zip(a,b)]
    return [x*x+y*y for x,y in vec]+[s for i,j in PAIRS for x,y in [vec[i]]
           for h,k in [vec[j]] for s in (x*h+y*k,y*h-x*k)]
def label_error(delta):
    d0,d1,d2,x,y,z,t,h,k=[q.mag() for q in delta]
    return max(d0+x+y+z+t,d1+x+y+h+k,d2+z+t+h+k)
def phase_grid(count):
    if count==12:return phases()
    assert count==16
    return [(u*(1-t*t)/(1+t*t)-v*2*t/(1+t*t),v*(1-t*t)/(1+t*t)+u*2*t/(1+t*t))
            for u,v in ((1,0),(0,1),(-1,0),(0,-1)) for t in (F(0),F(1,5),F(5,12),F(2,3))]

def parameters(count):
    assert count in (12,16)
    return (W,GAMMA) if count==12 else (F(79,100),F(979,1000))

def node_error(shape,records,count):
    assert len(records)==count**2
    w,gamma=parameters(count)
    parts=rows(list(map(I.box,shape)),lambda x:x.sqrt())
    l=list(shape[:4])+[2-sum(shape[:4])]
    traces=[1-a for a in l]
    ph=phase_grid(count)
    for (a,b),(c,d) in zip(ph,ph[1:]+ph[:1]):
        assert a*a+b*b==1 and a*d>b*c and (1+a*c+b*d)/2>gamma**2
    table=[[coordinates(a,b,(I.box(x),I.box(y))) for x,y in ph] for a,b in parts]
    err=F(0)
    for (i,j),groups in zip(product(range(count),repeat=2),records):
        for m,(c,sim,T) in enumerate(zip(traces,aggregate(groups),table)):
            E=T[i if m<2 else j if m>2 else 0]
            dif=[M-w*A-(1-w)*c*int(k<3)/3 for k,(M,A) in enumerate(zip(sim,E))]
            err=max(err,label_error(dif)/c)
    return err
def spatial(shape,widths):
    c=[1-a for a in shape[:4]]+[sum(shape[:4])-1]
    core=rows(list(map(I.box,shape)),lambda x:x.sqrt())
    try:
        box=rows([I.box(s-w,s+w) for s,w in zip(shape,widths)],lambda x:x.sqrt())
    except AssertionError: return None
    worst=F(0)
    for (a,b),(A,B),cj in zip(core,box,c):
        dz=upper_root(sum((interval(m-n).mag()+interval(h-k).mag())**2 for m,n,h,k in zip(A,a,B,b)))
        worst=max(worst,(2*upper_root(cj)+dz)*dz/cj)
    return worst
def accepts(shape,widths,node,count):
    r=spatial(shape,widths)
    return r is not None and (2*V/U-1)*r+V/U*(1-parameters(count)[1])/2<(1-V/node)/3
def box_for(shape,node,count):
    w=[F(1,2**30)]*6
    assert accepts(shape,w,node,count)
    # First enlarge all six directions together; then spend spare margin by axis.
    while accepts(shape,[2*t for t in w],node,count): w=[2*t for t in w]
    for j in (4,5,0,1,2,3):
        for factor in (F(2),F(3,2),F(5,4)):
            new=w.copy(); new[j]*=factor
            if accepts(shape,new,node,count): w=new
    return w
