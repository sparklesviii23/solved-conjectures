"""A uniform exact projective simulation of two independently variable binary POVMs."""
from fractions import Fraction as F
import gzip
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from frame import AMPLITUDES, PAIRS, rest_rays

AXES=tuple(tuple(int(i==j) for j in range(9)) for i in range(3))
I=tuple(sum(v) for v in zip(*AXES))

def lin(*terms):
    return tuple(sum(c*m[i] for c,m in terms) for i in range(9))

def tr(a):
    return sum(a[:3])

def outer(col):
    result=[r*r+s*s for r,s in col]
    for i,(a,b) in enumerate(col):
        for c,d in col[i+1:]:
            result.extend((a*c+b*d,b*c-a*d))
    return tuple(result)

def positive(a):
    x,y,z,r,s,t,u,v,w=a
    second=x*y-r*r-s*s
    third=(second*z-x*(v*v+w*w)-y*(t*t+u*u)
           +2*((r*v-s*w)*t+(s*v+r*w)*u))
    return x>0 and second>0 and third>0

def atoms(record):
    for labels,weight,initial in record['atoms']:
        n=len(labels)
        assert n in (2,3) and len(set(labels))==n and len(initial)==n-1
        mats=[list(row) for row in initial]
        if n==3:
            for a in mats:
                a[2]+=weight-tr(a)
        mats.append(lin((weight,I),*((-1,a) for a in mats)))
        pad=1
        while not all(positive(lin((1,a),(pad,I))) for a in mats):
            pad*=2
        for label,a in zip(labels,mats):
            assert 0<=label<9
            if n==3:
                assert tr(a)+3*pad==weight+n*pad
            yield label,lin((1,a),(pad,I))

def independent(rows):
    m=[list(map(F,a)) for a in rows]
    for i in range(9):
        j=next((k for k in range(i,9) if m[k][i]),None)
        if j is None:return False
        m[i],m[j]=m[j],m[i]
        for k in range(i+1,9):
            ratio=m[k][i]/m[i][i]
            m[k]=[a-ratio*b for a,b in zip(m[k],m[i])]
    return True

def verify():
    record=json.loads(gzip.decompress(Path(__file__).with_name('fixed.json.gz').read_bytes()))
    v=F(83,100)
    den=record['den']
    eta=v/F(record['trial'],den)
    assert 0<eta<1
    unit=eta/den
    alpha=(1-v)/3
    targets=[]
    flows=[]
    branch_mass=0
    center=[]
    for indices,ab,raw in zip(PAIRS,AMPLITUDES,record['branches']):
        i,j=indices
        a,b=ab
        p,q,f=AXES[i],AXES[j],AXES[3-i-j]
        l,r=a*a,b*b
        hi,lo=max(l,r),min(l,r)
        mass,mix,flag,h,escape=raw
        h=min(v,max(F(0),h*unit))
        mass=max(mass*unit,(v-h)*a*b)
        mix=max(F(0),min(mass,mix*unit))
        assert 0<=mix<=mass and (v-h)*a*b<=mass
        targets.extend((lin(((v-h)*l-mass+mix,p),(-mix,q),(alpha*l,I),(-h*(hi-l),f)),
                        lin(((v-h)*r-mass+mix,q),(-mix,p),(alpha*r,I),(-h*(hi-r),f))))
        exit_effect=lin((hi-l,p),(hi-r,q),(lo,f))
        for total,allocation,effect in ((mass,flag,f),(h,escape,exit_effect)):
            alloc=[max(0,z) for z in allocation]
            if total:
                assert len(alloc)==9 and sum(alloc)>0
                flows.append(([total*z/sum(alloc) for z in alloc],effect))
        branch_mass+=mass+h*hi
        # An explicit independently oriented rank-one member. Complex phases
        # differ across the two planes. The third coordinate is absent.
        phase=(F(3,5),F(4,5)) if i==0 else (F(5,13),F(12,13))
        for sign in (-1,1):
            col=[(0,0)]*3
            col[i]=(a,0)
            col[j]=(sign*b*phase[0],sign*b*phase[1])
            center.append(lin((F(1,2),outer(col))))
    rest=[outer(z) for z in rest_rays()]
    center+=rest
    assert len(center)==9 and lin(*((1,m) for m in center))==I and independent(center)
    targets.extend(lin((v,e),(alpha*tr(e),I)) for e in rest)
    for flow,e in flows:
        targets=[lin((1,r),(-p,e)) for r,p in zip(targets,flow)]
    for label,e in atoms(record):
        targets[label]=lin((1,targets[label]),(-unit,e))
    residual=lin(*((1,r) for r in targets))
    assert residual==lin((residual[0],I)) and 0<residual[0]<1-branch_mass
    for r in targets:
        assert positive(lin((3,r),(-F(2,3)*tr(r),I)))
    # Lower trace for either rank-one child of each pair, independent of direction.
    cmin=min(*(min(a*a,b*b) for a,b in AMPLITUDES),*(tr(r) for r in rest))
    above=F(793129,1000000)
    x=1+2*above
    assert x>2 and 9*x**3-36*x**2+36*x-8>0
    radius=F(1,8000)
    assert (1-above/v)*cmin/3 > (6*above-1)*radius
    lifted=3*v/(4-v)
    four=F(782331,1000000)
    four_radius=F(1,200000)
    assert lifted==F(249,317)>four>F('0.78233002283306')
    assert (1-four/lifted)*cmin/4 > (8*four-1)*four_radius
    print(f'The same family with a sharp flag passes in dimension four at {lifted}.')
    print(f'Every normalized ten-effect POVM within per-effect operator distance {four_radius} of a rank-one flagged member passes at {four}.')
    print(f'Two independent binary refinements pass at {v}; all nine frame coordinates independent at the exhibited member.')
    print(f'Every normalized nine-effect POVM within per-effect operator distance {radius} of a rank-one member passes at {above}.')
if __name__=='__main__':verify()
