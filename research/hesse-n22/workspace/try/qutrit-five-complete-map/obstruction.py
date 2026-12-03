"""Upper certificates for the five normalized deletions, with outward intervals."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from chart import rows
from enclose import I,interval,S
from fibres import phase_grid
import json
from pathlib import Path
KEYS=list(combinations_with_replacement(range(4),3))
def cell_geometry(shape,angles,radius=F(0)):
    L=[I.box(v-radius,v+radius) for v in shape];parts=rows(L,lambda x:x.sqrt());ph=phase_grid(16)
    c=[1-l for l in L[:4]]+[sum(L[:4])-1]
    h=[]
    for i,(a,b) in enumerate(parts):
        x,y=ph[angles[0 if i<2 else 1]]
        x=I.box(x-radius,x+radius);y=I.box(y-radius,y+radius)
        h.append([(s+t*x,t*y) for s,t in zip(a,b)])
    overlaps=[[None]*5 for i in c]
    for i,j in combinations(range(5),2):
        re=sum(x*u+y*v for (x,y),(u,v) in zip(h[i],h[j]))
        im=sum(x*v-y*u for (x,y),(u,v) in zip(h[i],h[j]))
        overlaps[i][j]=overlaps[j][i]=(re*re+im*im)/(c[i]*c[j])
    deletions=[]
    for i in range(5):
        d=[c[j]*(1+c[i]*overlaps[i][j]/(1-c[i])) for j in range(5) if i!=j]
        z=[(1-x).sqrt() for x in d]
        vec=[[int(j==k)-z[j]*z[k]/(1+z[-1]) for k in range(3)] for j in range(3)]+[[-x for x in z[:3]]]
        effects=[[v[0]*v[0],v[1]*v[1],v[2]*v[2],v[0]*v[1],v[0]*v[2],v[1]*v[2]] for v in vec]
        deletions.append((d,effects))
    return c,overlaps,deletions
def minors(A):
    a,b,c,x,y,z=A
    return a,a*b-x*x,a*b*c+2*x*y*z-a*z*z-b*y*y-c*x*x
def check_proof(rec,mutate=False,radius=F(1,10**12)):
    shape=list(map(F,rec['shape']))
    assert len(rec['dual'])==len(rec['upper_levels'])==5 and len(shape)==6
    c,t,ds=cell_geometry(shape,rec['angles'],radius)
    scores=[]
    for b,(d,E),witness in zip(rec['upper_levels'],ds,rec['dual']):
        b=F(b);scores.append(b);D=10**8
        ys=witness['scores']
        assert len(ys)==4 and all(len(y)==6 and all(type(x) is int for x in y) for y in ys)
        cap=None
        assert len(witness['blocks'])==len(KEYS)
        for labs,(h,s) in zip(KEYS,witness['blocks']):
            assert len(h)==6 and len(s)==3
            if mutate: h=[v-10**8*int(j<3) for j,v in enumerate(h)]
            for j,r in zip(labs,s):
                assert min(minors([a+r*int(k<3)-v for k,(a,v) in enumerate(zip(h,ys[j]))]))>0
            value=sum(h[:3])+sum(s)
            cap=value if cap is None else max(cap,value)
        target=0
        for y,A,l in zip(ys,E,d):
            target+=b*sum(y[k]*a*(1 if k<3 else 2) for k,a in enumerate(A))+(1-b)*l*sum(y[:3])/3
        assert interval(target-cap).l>0 # no projective mixture can attain this payoff
    r=[(1-v).sqrt() for v in c];g=[1/x-1 for x in r]
    p=[x*(1+x) for x in r];p=[x/sum(p) for x in p]
    white=[]
    for j in range(5):
        W=sum(p[i]*((1/scores[i]-1)*(1+c[i]*t[i][j]/(1-c[i]))+3*g[i]*g[i]*t[i][j]) for i in range(5) if i!=j)
        white.append(F(W.l,S))
    lo=sum(F(v.l,S)*(w/3+max(F(0),1-F(1,3)/w)) for v,w in zip(c,white))
    assert lo>F(2,5)>F(1,3)
    return lo

if __name__=='__main__':
    print('EXACT deletion-repair overhead exceeds 2/5',check_proof(json.loads(Path(__file__).with_name('obstruction.json').read_text())))
