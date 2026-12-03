"""Six-coordinate shape cover, including its exact residual polytope volume."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import factorial
from functools import lru_cache
import json,gzip
from low_cover import read_blob
from verify_directional import Interval

def centre():
    data=json.loads(gzip.decompress(read_blob('five_cell_nodes.json.gz')))
    rows=[list(map(Q,row)) for row in data['frame']]
    rows=[rows[i] for i in [0,1,4,2,3]]
    dot=lambda v,w:sum(a*b for a,b in zip(v,w))
    b=[1-dot(r,r) for r in rows]
    def diag(i,j):return Interval((b[i]-b[j])**2+4*dot(rows[i],rows[j])**2).sqrt()
    return list(map(Interval,b[:4]))+[diag(0,1),diag(3,4)]

def bound_cell(box):
    b1,b2,b3,b4,x,y=box
    b5=2-b1-b2-b3-b4
    bs=[b1,b2,b3,b4,b5]
    width=lambda a:a.hi-a.lo
    if min(z.lo for z in bs+[x,y])<=0:return False
    if min(1-z.hi for z in bs)<=0:return False
    if any(a.hi>=b.lo for a,b in zip(bs,bs[1:])):return False
    cos=(b3*b3-x*x-y*y)/(2*x*y)
    def components(b,c,l):
        z=(l*l+b*b-c*c)/(2*l)
        square=b*b-z*z
        if square.lo<=0:return None
        return z,l-z,square.sqrt()
    left=components(b1,b2,x);right=components(b4,b5,y)
    if left is None or right is None or max(-cos.lo,cos.hi)>=1:return False
    sin=(1-cos*cos).sqrt()
    # Axis (sin,0,cos) and perpendicular (cos,0,-sin) have same diameter bound.
    axis=width(sin)+width(cos)
    L1,L2,Lr=left;R1,R2,Rr=right
    raw=[width(L1)+width(Lr),width(L2)+width(Lr),width(x)+width(y)+y.hi*axis]
    for z in (R1,R2):
        raw.append(width(z)+width(Rr)+(max(-z.lo,z.hi)+Rr.hi)*axis)
    errors=[width(b.sqrt())+(r+width(b))/b.lo for b,r in zip(bs,raw)]
    projection=2*sum(errors)
    if projection>=Q(1,2):return False
    relative=6*projection/min(1-b.hi for b in bs)
    return relative<=Q(1,1000)

def certified_cell():
    c=centre()
    for depth in range(8,48):
        n=2**depth
        a=[int(k.lo*n) for k in c]
        if not all(Q(j,n)<=k.lo<=k.hi<=Q(j+1,n) for j,k in zip(a,c)):continue
        box=[Interval(Q(j,n),Q(j+1,n)) for j in a]
        if bound_cell(box):return a,n
    raise AssertionError("Missing interior shape cell")

# Exact halfspace-volume computation. Chamber variables are b1..b4,x,y.
def inequalities(cut,collision=True):
    # Each row is the affine form constant+row.x >= 0.
    zero=(Q(0),)*7
    def affine(i):return tuple(Q(k==i) for k in range(7))
    def scale(k,a):return tuple(k*t for t in a)
    def plus(*args):return tuple(map(sum,zip(*args)))
    def sub(a,b):return plus(a,scale(-1,b))
    one=affine(0)
    b=[affine(i) for i in range(1,5)]
    b.append(sub(scale(2,one),plus(*b)))
    x,y=affine(5),affine(6)
    inequalities=[b[0],sub(scale(1-cut,one),b[-1])]
    inequalities += [sub(v,u) for u,v in zip(b,b[1:])]
    for a,c,d in [(b[0],b[1],x),(x,b[2],y),(b[3],b[4],y)]:
        inequalities += [sub(plus(a,c),d),sub(plus(a,d),c),sub(plus(c,d),a)]
    if collision:
        # Since c2>=1/2 and c5>=cut, these two inequalities retain the core.
        for i,j,l,lower in [(0,1,x,Q(1,2)),(3,4,y,cut)]:
            inequalities.append(sub(sub(sub(sub(scale(2,one),b[i]),b[j]),l),scale(lower/20000,one)))
    return inequalities

def reduce_rows(rows,det=False):
    m=[list(r) for r in rows]
    if not m:return 0
    rank=0;v=1
    for j in range(len(m[0])):
        k=next((i for i in range(rank,len(m)) if m[i][j]),None)
        if k is None:continue
        if k!=rank:m[rank],m[k]=m[k],m[rank];v=-v
        pivot=m[rank][j];v*=pivot
        for a in range(rank+1,len(m)):
            if m[a][j]:
                h=m[a][j]/pivot
                for z in range(j,len(m[a])):m[a][z]-=h*m[rank][z]
        rank+=1
    return (v if rank==len(m) else 0) if det else rank

def poly_volume(cut,collision=True):
    d=6;conditions=[]
    def unit(i,c,s):
        return (Q(c),)+tuple(Q(s*(k==i)) for k in range(d))
    for i in range(d):conditions.extend([unit(i,0,1),unit(i,1,-1)])
    verts={tuple(map(Q,v)) for v in product((0,1),repeat=d)}
    def evalf(a,v):return a[0]+sum(x*y for x,y in zip(a[1:],v))
    def incident(v):return frozenset(i for i,h in enumerate(conditions) if evalf(h,v)==0)
    for h in inequalities(cut,collision):
        heights={v:evalf(h,v) for v in verts}
        neg=[v for v in verts if heights[v]<0]
        if not neg:conditions.append(h);continue
        pos=[v for v in verts if heights[v]>0]
        active={v:incident(v) for v in pos+neg}
        kept={v for v in verts if heights[v]>=0}
        for v,w in product(pos,neg):
            shared=active[v]&active[w]
            if len(shared)<d-1 or reduce_rows([conditions[i][1:] for i in shared])<d-1:continue
            t=heights[v]/(heights[v]-heights[w])
            kept.add(tuple(x+t*(y-x) for x,y in zip(v,w)))
        verts=kept;conditions.append(h)
    verts=sorted(verts)
    faces=[frozenset(i for i,v in enumerate(verts) if evalf(h,v)==0) for h in conditions]
    def differences(ids):
        a,*others=ids
        return [[x-y for x,y in zip(verts[b],verts[a])] for b in others]
    @lru_cache(None)
    def triangulate(ids,k):
        if len(ids)==k+1:return [tuple(ids)]
        a=min(ids);pieces=[]
        facets={f&ids for f in faces if a not in f and len(f&ids)>=k}
        for f in facets:
            if reduce_rows(differences(f))!=k-1:continue
            pieces.extend((a,)+s for s in triangulate(f,k-1))
        assert pieces
        return pieces
    cells=triangulate(frozenset(range(len(verts))),d)
    return sum(abs(reduce_rows(differences(cell),True)) for cell in cells)/factorial(d)

def verify_partition():
    import five_node_check
    five_node_check.verify()
    a,n=certified_cell()
    H=inequalities(Q('.047'))
    for point in product(*[(Q(j,n),Q(j+1,n)) for j in a]):
        assert all(h[0]+sum(x*y for x,y in zip(h[1:],point))>0 for h in H)
    assert poly_volume(Q(0),False)==Q(1,4320)
    vol=poly_volume(Q('.047'))
    print("Certified dyadic cell lower numerators",a,"denominator",n)
    print("Exact remaining coordinate volume in shape partition",vol,"minus",Q(1,n**6))
