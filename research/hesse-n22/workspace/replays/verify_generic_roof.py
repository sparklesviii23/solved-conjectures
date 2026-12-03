"""Exact rational score-roof verifier plus a small executable fixture.
The qubit fixture is not a candidate for the flagged-Hesse problem.
"""
from itertools import combinations, combinations_with_replacement
from collections import Counter
import sympy as S
Q=S.Rational

def rational(x):
    a,b=S.expand_complex(x).as_real_imag()
    return a.is_Rational is True and b.is_Rational is True

def hermitian_rational(A):
    return A.rows==A.cols and A==A.H and all(rational(x) for x in A)

def psd(A):
    assert hermitian_rational(A)
    for k in range(1,A.rows+1):
        for J in combinations(range(A.rows),k):
            val=S.expand(A.extract(J,J).det())
            assert val.is_Rational is True
            if val<0: return False
    return True

def verify(E,W,v,certificate):
    d=E[0].rows; n=len(E)
    assert len(W)==n and v.is_Rational and 0<=v<=1
    assert all(X.shape==(d,d) and hermitian_rational(X) for X in E+W)
    assert sum(E,S.zeros(d))==S.eye(d) and all(psd(X) for X in E)
    patterns=set(combinations_with_replacement(range(n),d))
    assert set(certificate)==patterns
    vals=[]
    for pat,(Y,t) in certificate.items():
        ranks=Counter(pat)
        assert set(t)==set(ranks) and all(x.is_Rational for x in t.values())
        assert Y.shape==(d,d) and hermitian_rational(Y)
        for a in ranks: assert psd(Y+t[a]*S.eye(d)-W[a])
        vals.append(S.trace(Y)+sum(r*t[a] for a,r in ranks.items()))
    B=max(vals)
    score=S.simplify(sum(S.trace(Wa*(v*Ea+(1-v)*S.trace(Ea)*S.eye(d)/d)) for Ea,Wa in zip(E,W)))
    return len(patterns), B, score, score-B

def test():
    X=S.Matrix([[0,1],[1,0]]); Z=S.diag(1,-1); I=S.eye(2)
    a=[X,-Q(3,5)*X+Q(4,5)*Z,-Q(3,5)*X-Q(4,5)*Z]
    W=[(I+A)/2 for A in a]
    E=[2*b*P for b,P in zip([Q(3,8),Q(5,16),Q(5,16)],W)]
    cert={}
    for i,j in combinations_with_replacement(range(3),2):
        Y=W[i] if i==j else (W[i]+W[j]+Q(9,10)*I)/2
        cert[(i,j)]=(Y,{k:Q(0) for k in {i,j}})
    out=verify(E,W,Q(1),cert)
    assert out==(6,Q(19,10),Q(2),Q(1,10))
    print('Exact rational witness fixture: patterns=%s roof=%s candidate=%s gap=%s'%out)
if __name__=='__main__': test()
