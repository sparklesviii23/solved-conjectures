"""Replay the rational ternary simulators on one two-angle family."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
import json,gzip
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'verify_five_global.pyz'))
def read_blob(name):return (root/'fibre.json.gz').read_bytes()
from verify_directional import Interval

def cmul(a,b):
    x,y=a
    s,t=b
    return x*s-y*t,x*t+y*s

def bar(a):
    return a[0],-a[1]

def pd(A):
    a,b,c=A[:3]
    x,y,z=[A[i:i+2] for i in (3,5,7)]
    norm=lambda p:p[0]**2+p[1]**2
    assert a>0 and a*b>norm(x)
    assert a*b*c+2*cmul(cmul(x,z),bar(y))[0]>a*norm(z)+b*norm(y)+c*norm(x)

def verify():
    data=json.loads(gzip.decompress(read_blob('five_cell_nodes.json.gz')))
    frame=[list(map(Q,r)) for r in data['frame']]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    assert all(dot(a,b)==(i==j) for i,a in enumerate(zip(*frame)) for j,b in enumerate(zip(*frame)))
    traces=[dot(r,r) for r in frame]
    perm=[(0,1),(0,2),(1,2)]
    projs=[]
    for idx,stored in zip([0,2],data['projectors']):
        a,b=traces[idx:idx+2]
        x=dot(frame[idx],frame[idx+1])
        den=Interval((a-b)**2+4*x*x).sqrt()
        assert den.lo>0
        h=(1+(a-b)/den)/2
        refs=[[h,x/den],[x/den,1-h]]
        hp=[[Q(k,10**12) for k in r] for r in stored]
        for i,j in product(range(2),repeat=2):
            err=refs[i][j]-hp[i][j]
            assert max(-err.lo,err.hi)<Q(1,10**11)
        projs.append(hp)
    nodes=[cmul(rot,((1-t*t)/(1+t*t),2*t/(1+t*t))) for rot in [(1,0),(0,1),(-1,0),(0,-1)] for t in [Q(0),Q(4,15),Q(11,19)]]
    gamma=Q('.965')
    for a,b in zip(nodes,nodes[1:]+nodes[:1]):
        assert dot(a,a)==1 and a[0]*b[1]>a[1]*b[0] and (1+dot(a,b))/2>gamma**2
    patterns=list(combinations_with_replacement(range(5),3))
    unit=10**9
    ident=[unit]*3+[0]*6
    seen=set()
    assert len(data['nodes'])==144
    if 'omit' in sys.argv: del data['nodes']['0,0']
    u=Q('.708')
    b=Q('.845')
    for key,(nominal,blocks) in data['nodes'].items():
        i,j=map(int,key.split(','))
        seen.add((i,j))
        if bar(nodes[i]) in nodes and bar(nodes[j]) in nodes:
            seen.add((nodes.index(bar(nodes[i])),nodes.index(bar(nodes[j]))))
        assert len(blocks)==len(patterns)
        total=0
        agg=[[0]*9 for _ in frame]
        for labels,block in zip(patterns,blocks):
            m=block[0]
            assert isinstance(m,int) and m>=0
            if not m:continue
            total+=m
            slots=[[s[0],s[1],unit-s[0]-s[1],*s[2:]] for s in block[1:]]
            assert len(slots)==2 and all(len(s)==9 for s in slots)
            slots.append([k-x-y for k,x,y in zip(ident,*slots)])
            for label,slot in zip(labels,slots):
                pd(slot)
                for k,z in enumerate(slot):agg[label][k]+=m*z
        f=[[(x,Q(0)) for x in r] for r in frame]
        for off,angle,h in zip([0,2],[i,j],projs):
            re,im=nodes[angle]
            for p,k in product(range(2),range(3)):
                v=sum(h[p][q]*frame[off+q][k] for q in range(2))
                f[off+p][k]=(frame[off+p][k]+(re-1)*v,im*v)
        w=Q(nominal,10**7)
        assert b<w<=1
        for a,r in enumerate(f):
            target=[dot(z,z) for z in r]+[z for i,j in perm for z in cmul(r[i],bar(r[j]))]
            errors=[abs(Q(k,total*unit)-w*z-((1-w)*traces[a]/3 if n<3 else 0)) for n,(k,z) in enumerate(zip(agg[a],target))]
            e=errors[:3]
            for (i,j),h in zip(perm,[sum(errors[k:k+2]) for k in (3,5,7)]):
                e[i]+=h
                e[j]+=h
            # row error <=4e-11, hence projector error <1e-9
            eps=max(e)+Q(1,10**9)
            assert (1-b/w)*traces[a]/3>(b/w)*(2/u-1)*eps
    assert len(seen)==144
    v=Q('.79')
    assert v/u*(1-gamma)/2 < (1-v/b)/3
    target=Q('.75')
    radius=Q(1,100)
    assert (1-target/v)/3>(2*target/u-1)*radius
    print('Certified two-angle family at',v,'using',len(seen),'phase pairs; relative neighborhood',radius,'at',target)

if __name__=='__main__':
    verify()
    import five_partition as partition
    partition.read_blob=read_blob
    a,N=partition.certified_cell()
    print('EXACT_FIBRE_CELL',a,N)
