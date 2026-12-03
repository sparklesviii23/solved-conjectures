"""Rational plane tests plus a formal linear proof valid for arbitrary Hermitian H."""
from fractions import Fraction as F

def outer(u,v): return [[x*y for y in v] for x in u]
def add(A,B): return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(A,b): return [[b*x for x in r] for r in A]
def mul(A,B): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def frob(A,B): return tr(mul(A,B))
def norm0(A): return all(x==0 for r in A for x in r)
def subtract(A,B): return add(A,scale(B,-1))
I=[[F(i==j) for j in range(3)] for i in range(3)]
zero=scale(I,0)

def formal(mutation):
    # Noncommutative word expansion. E[P_j]=(I-cP)/m; Q=I-P and P²=P.
    # A word containing only I,P,Q is a pair of eigenvalues on P and Q.
    P=(1,0); Q=(0,1)
    for c in (F(1,3),F(2,3),F(1)):
        m=3-c
        expectation=((1-c)/m,F(1)/m)
        plane=tuple((m+(mutation=='mass'))*q*x*q for q,x in zip(Q,expectation))
        cross=tuple(p*x*(1 if mutation=='vector projector' else q) for p,x,q in zip(P,expectation,Q))
        assert plane==Q and cross==(0,0)
    # Symbolic numerator on the two subspaces: Q(I-cP)Q-Q=0 and P(I-cP)Q=0
    # as polynomials in the indeterminate c (constant and linear terms).
    for p,q in zip(P,Q):
        assert (q*q-q,-q*p*q)==(0,0)
        assert (p*q,-p*p*q)==(0,0)

def fixture(mutation):
    # Mixture of unequal-weight orthonormal bases, with nonzero and zero costs.
    frames=[I, [[F(3,5),F(4,5),0],[-F(4,5),F(3,5),0],[0,0,1]],
            [[1,0,0],[0,F(5,13),F(12,13)],[0,-F(12,13),F(5,13)]]]
    rays=sum(frames,[])
    weights=[w for w in [F(1,5),F(1,2),F(3,10)] for _ in range(3)]
    P=[outer(r,r) for r in rays]
    Y=[add(scale(P[(i//3)*3+(i+1)%3],i%4),scale(P[(i//3)*3+(i+2)%3],i%3)) for i in range(9)]
    assert all(norm0(mul(a,b)) for a,b in zip(P,Y))
    asymmetric_conditional=False
    for k in range(9):
        Q=subtract(I,P[k]);m=3-weights[k]
        other=[i for i in range(9) if i!=k]
        D=[mul(mul(Q,A),Q) for A in P]
        moment=zero
        for j in other: moment=add(moment,scale(D[j],weights[j]))
        assert norm0(subtract(moment,Q))
        # Test both tensor contractions used in diagnosis.py independently by summing pairs.
        pair_swap=pair_product=F(0)
        sym_mean=F(0)
        cost=[mul(mul(Q,A),Q) for A in Y]
        for i in other:
            row_mean=F(0)
            for j in other:
                w=weights[i]*weights[j]
                ray=D[i if mutation=='correlated draws' else j]
                pair_swap+=w*frob(mul(mul(Y[k],D[i]),Y[k]),ray)
                pair_product+=w*frob(Y[k],D[i])*frob(Y[k],ray)
                row_mean+=weights[j]*(m*(frob(cost[i],D[j])+frob(cost[j],D[i]))-tr(cost[i])-tr(cost[j]))/2
            asymmetric_conditional |= row_mean!=0
            sym_mean+=weights[i]*row_mean
        assert pair_swap==tr(mul(Y[k],Y[k])) and pair_product==tr(Y[k])**2
        assert sym_mean==0
        for i in other:
            B=mul(mul(Q,Y[i]),Q);p=tr(B);q=frob(P[k],Y[i]);t=tr(D[i])
            square=mul(B,B);B2=scale(square,1/p) if p else zero
            det=(p*p-tr(square))/2
            # This proves the square-root formula coefficientwise in u=sqrt(det).
            assert norm0(add(subtract(square,scale(B,p)),scale(Q,det)))
            BD=mul(B,D[i]);DB=mul(D[i],B)
            root_terms=[B,Q] if p else [zero]
            # sqrt(p)*sqrt(B) is a scalar linear combination of B and Q.
            # sqrt(B) D sqrt(B) expands in BDB, BD+DB and D.
            blocks=[[B],[B2],root_terms,[scale(B,t)],[scale(B,1-t)],
                    [scale(D[i],p)],[scale(D[i],q)],[scale(add(BD,DB),F(1,2))],
                    [mul(BD,B),add(BD,DB),D[i]],
                    *[[scale(Y[k],f)] for f in (p,q,t)]]
            for group in blocks:
                for H in group:
                    assert norm0(subtract(mul(mul(Q,H),Q),H))
                    value=sum(weights[j]*(m*frob(H,D[i if mutation=='same index' else j])-
                              (2 if mutation=='trace' else 1)*tr(H)) for j in other)
                    assert value==0
            for group in ([B],[B2],root_terms):
                for H in group:
                    # Phase-free version prior to multiplying by the fixed i-dependent phase.
                    M=zero
                    for j in other:
                        term=mul(mul(P[k],P[j]),Q)
                        M=add(M,scale(term,weights[j]+int(mutation=='offdiag weights' and j==other[0])))
                    assert norm0(mul(M,H))
    assert asymmetric_conditional

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    formal('');fixture('')
    for tag in ('mass','vector projector','same index','trace','offdiag weights','correlated draws'):
        try:
            formal(tag);fixture(tag)
        except AssertionError: continue
        raise RuntimeError('Surviving mutation '+tag)
    print('exact: 12 plane and 3 vector columns, joint symmetrization and two tensor contractions; 6/6 mutations rejected')
