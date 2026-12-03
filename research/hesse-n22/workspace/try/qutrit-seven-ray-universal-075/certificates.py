"""Verify the structured six-ray theorem and the 56-basis obstruction."""
from algebra import *
from itertools import combinations,permutations
def aggregate(records,n,mutation):
    mats=[eye(0) for i in range(n)];mass=0;S=10**9
    for labs,w,*both in records:
        assert len(labs)==3 and len(both)==2 and type(w) is int and w>0
        def slot(vals):
            assert len(vals)==8 and all(type(x) is int for x in vals)
            a,b,x,y,z,t,h,k=vals
            if mutation=='slot':a=-S
            A=[[C(a),C(x,y),C(z,t)],[C(x,-y),C(b),C(h,k)],[C(z,-t),C(h,-k),C(S-a-b)]]
            return sc(A,F(1,S))
        A,B=map(slot,both);third=sub(sub(eye(),A),B)
        for i,M in zip(labs,(A,B,third)):
            assert 0<=i<n and pd(M) and tr(M)==1
            mats[i]=add(mats[i],sc(M,w))
        mass+=w
    assert mass>0
    mats=[sc(M,F(1,mass)) for M in mats]
    total=eye(0)
    for M in mats:total=add(total,M)
    assert total==eye()
    return mats
def lock(z,mats,v):
    for x,N in zip(z,mats):
        k=sub(eye(),proj(x));t=tr(N)
        assert t>0 and pd(sub(eye((1-v)*t/3),mul(k,mul(N,k))))
def powers():
    return [C(1),C(F(-1,2),F(1,2)),C(F(-1,2),F(-1,2))]
def hesse(rec,mutation):
    z=[[C(1),w,C()] for w in powers()]+[[C(1),C(),w] for w in powers()]
    mats=aggregate(rec,6,mutation);v=F(79,100)
    lock(z,mats,F(9,10) if mutation=='threshold' else v)
    delta=F(1,50)
    assert (roots((1-v)/3)[1]+delta)**2<F(1,12)
    # All 36 deletions: recognises a matching six-ray core by the Bargmann
    # invariants, which specify the phase-aligned Gram matrix (nonzero overlaps).
    def gram(L):
        return [[sum(q.bar()*r for q,r in zip(x,y)) for y in L] for x in L]
    sample=[[C(),C(1),-w] for w in powers()]
    H=[s[d:]+s[:d] for d in range(3) for s in sample]
    G=gram(H);ref=gram(z)
    def key(G,p):
        i=p[0]
        return tuple(v for a,b in combinations(p[1:],2) for c in [G[i][a]*G[a][b]*G[b][i]] for v in (c.a,c.b))
    assert all(G[i][i]==2 and all(G[i][j].norm2()==1 for j in range(i)) for i in range(9))
    assert all(ref[i][i]==2 and all(ref[i][j].norm2()==1 for j in range(i)) for i in range(6))
    # Precompute all realisations once; each comparison covers six ordered rays.
    keys={key(ref,p) for p in permutations(range(6))}
    for seven in combinations(range(9),7):
        assert any(key(G,six) in keys for six in combinations(seven,6))
    print('EXACT Hesse six-ray core at 79/100, all 36 seven-subsets and arbitrary seventh ray; projector radius 1/50 at 3/4')
def barrier(d,mutation):
    S=d['scale'];z=[[C(F(a,S),F(b,S)) for a,b in row] for row in d['z']]
    assert len(z)==7 and len(d['basis'])==56
    P=[proj(q) for q in z];W=eye(0)
    for w,T in zip(d['w'],P):
        assert w>=0;W=add(W,sc(T,F(w,S)))
    m=F(d['floor'],S)*(F(9,10) if mutation=='conditioning' else 1);assert pd(sub(W,eye(m))) and pd(sub(eye(2*m),W))
    M=[matrix(A,S) for A in d['cost']];assert all(pd(A) for A in M)
    K=[sub(eye(),A) for A in P];Y=[mul(k,mul(A,k)) for k,A in zip(K,M)]
    assert all(mul(T,y)==eye(0) for T,y in zip(P,Y))
    t=[tr(y) for y in Y];assert min(t)>0
    lock(z,aggregate(d['blocks'],7,mutation),F(79,100))
    triples=list(combinations(range(7),3))+list(combinations(range(7),2))
    peak=None
    for T,rec in zip(triples,d['basis']):
        U,H,A=(matrix(rec[key],S) for key in ('U','H','A'))
        h=F(1,100);assert pd(sub(H,eye(h))) and frob(H)<4
        raw=[z[i] for i in T]
        if len(raw)==2:raw.append(cross(*raw))
        err=0
        for orig,col in zip(raw,zip(*A)):
            lo,hi=roots(sum(x.norm2() for x in orig));assert lo>0
            err+=hi/lo-1+roots(sum((x*(1/lo)-y).norm2() for x,y in zip(orig,col)))[1]
        defect=frob(sub(mul(adj(U),U),eye()));assert defect<F(1,100000)
        resid=err+frob(sub(A,mul(U,H)))+4*defect
        e=defect+2*resid/h
        assert e<F(1,10000)
        # Uniform over every assignment of these three columns, repeated labels included.
        tau=F(1,8) if mutation=='cost' else F(1,12)
        top=sum(max(tau*ti-inner(col,y)+3*e*ti for ti,y in zip(t,Y)) for col in zip(*U))/sum(t)
        assert top<-F(1,200)
        if T==triples[d['adapt']['index']]:
            R=matrix(d['adapt']['rotation'],S)
            a,b=d['adapt']['axes'];assert a<b and 0<=a and b<3 and len(T)==3
            k=3-a-b
            assert all(R[j][k]==int(j==k) and R[k][j]==int(j==k) for j in range(3))
            delta=frob(sub(mul(adj(R),R),eye()))
            assert delta<F(1,10000)
            # R is block diagonal, so its nearest unitary is exactly a
            # two-plane change. Uhat R approximates the corresponding basis.
            approximate=mul(U,R);err=e*(1+delta)+delta
            lower=sum(t[i]/12-inner(col,Y[i])-3*err*t[i] for i,col in zip(T,zip(*approximate)))/sum(t)
            assert lower>F(1,100)
            if mutation=='omit-rotation':
                assert sum(t[i]/12-inner(col,Y[i])-3*e*t[i] for i,col in zip(T,zip(*U)))>0
        peak=top if peak is None else max(peak,top)
    print('EXACT admissible rational seven-ray set: every 56-library score < -1/200, unrestricted lock >= 79/100 and a single Givens response > 1/100')
