"""Certify the physical uneven-weight B3 POVM for arbitrary input states and costs."""
from fractions import Fraction as F
from importlib.resources import files
from itertools import combinations
import gzip
import json
from track4 import verify_rational as r
from track4.cut_archive import sqrt_interval


def verify(rec=None):
    if rec is None:
        rec=json.loads(gzip.decompress(files(__package__).joinpath('shared_primal.json.gz').read_bytes()))
    den=rec['den']
    h=F(rec['h'],den)
    flux=tuple(F(x,100) for x in (48,35,63))
    projectors,weights=[],[]
    for g in range(3):
        i,j=(g+1)%3,(g+2)%3
        aa,bb=flux[i],1-flux[j]
        a,b=aa/(aa+bb),bb/(aa+bb)
        z,z3=sqrt_interval(a*b)[0],sqrt_interval(3*a*b)[0]
        off=3+2*list(combinations(range(3),2)).index(tuple(sorted((i,j))))
        for k in range(3):
            p=[F(0)]*9
            p[i],p[j]=a,b
            p[off]=z if k==0 else -z/2
            p[off+1]=(0,-1,1)[k]*(1 if i<j else -1)*z3/2
            projectors.append(p)
            weights.append((aa+bb)/3)
    assert tuple(sum(c*v for c,v in zip(weights,column)) for column in zip(*projectors))==r.I
    # Correct slot frequencies exactly with B^t(BB^t)^-1, using
    # BB^t=21 I+7 J for the incidence matrix of all triples.
    m=[F(x,den) for x in rec['m']]
    assert len(m)==len(rec['q'])==84
    errors=[c-sum(q for q,t in zip(m,r.TRIPLES) if i in t) for i,c in enumerate(weights)]
    direction=[x/21-sum(errors)/252 for x in errors]
    m=[mass+sum(direction[i] for i in t) for mass,t in zip(m,r.TRIPLES)]
    assert min(m)>0 and sum(m)==1
    assert all(sum(q for q,t in zip(m,r.TRIPLES) if i in t)==weights[i] for i in range(9))
    def decode(row):
        x,y,*off=[F(z,den) for z in row]
        assert len(off)==6
        return (x,y,1-x-y,*off)
    received=[r.ZERO]*9
    for t,mass,qs in zip(r.TRIPLES,m,rec['q']):
        q1,q2=map(decode,qs)
        for i,q in zip(t,(q1,q2,r.sub(r.I,r.add(q1,q2)))):
            assert r.psd(q) and r.trace(q)==1
            received[i]=r.add(received[i],r.mul(mass,q))
    lower=F(rec['lower'],10**6)
    a=lower/h
    assert 0<lower<h<1
    residues=[]
    for c,p,actual in zip(weights,projectors,received):
        delta=r.sub(r.add(r.mul(c*lower,p),r.mul(c*(a-lower)/3,r.I)),r.mul(a,actual))
        residues.append(r.sqrt_down(r.pair(delta,delta))+F(1,10**16)+F(1,10**22))
    # Send (R_i-R_j)/9 through the i,j pair. Sum R_i=0 on the
    # exact tight frame. Each slot is incident on just two edge flows.
    pair_mass={(i,j):sum(q for q,t in zip(m,r.TRIPLES) if i in t and j in t)
               for i,j in combinations(range(9),2)}
    transfers={ij:(residues[ij[0]]+residues[ij[1]])/(9*mass)
               for ij,mass in pair_mass.items()}
    loss=max(sum(transfers[tuple(sorted((i,j)))] for j in t if j!=i)
             for t in r.TRIPLES for i in t)
    assert loss < (1-a)/3,(float(loss),float((1-a)/3))
    assert lower == F(808755,10**6)
    upper = dual(projectors,weights)
    print('Unequal-weight B3 physical POVM: exact all-cost simulator at',lower,
          '; unrestricted upper',float(upper))
    return lower,upper


def dual(projectors,weights):
    rec=json.loads(gzip.decompress(files(__package__).joinpath('shared_dual.json.gz').read_bytes()))
    den=rec['den']
    def decode(row):
        assert len(row)==9 and all(type(z) is int for z in row)
        return tuple(F(z,den) for z in row)
    w=list(map(decode,rec['W']))
    assert len(w)==9 and len(rec['roofs'])==84
    supports=[]
    for t,(H,d) in zip(r.TRIPLES,rec['roofs']):
        H=decode(H)
        d=[F(z,den) for z in d]
        assert len(d)==3
        for j,z in zip(t,d):
            assert r.psd(r.sub(r.add(H,r.mul(z,r.I)),w[j]))
        supports.append(r.trace(H)+sum(d))
    cap=max(supports)
    for i in range(9):
        for j in range(9):
            assert r.psd(r.sub(r.add(r.mul(cap-r.trace(w[i]),r.I),w[i]),w[j]))
    baseline=sum(c*r.trace(a)/3 for c,a in zip(weights,w))
    slope=sum(c*r.pair(a,p) for c,a,p in zip(weights,w,projectors))-baseline
    # Each exact projector lies within 1e-22 in operator norm of its nominal.
    # Bound trace(W delta) using the nuclear norm <= 3 times Frobenius.
    slope-=sum(3*F(1,10**22)*c*(r.sqrt_down(r.pair(a,a))+F(1,10**16)) for c,a in zip(weights,w))
    assert slope>0 and cap>baseline
    bound=(cap-baseline)/slope
    assert bound < F(808770,10**6)
    return bound
