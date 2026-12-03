"""Sharp Hesse seven-label lock via a strictly positive balanced polar mixture."""
from algebra import *
from certificates import powers
from itertools import combinations,permutations
def dot(x,y):return sum(u.bar()*v for u,v in zip(x,y))
def check(d,mutation):
    D=d['scale'];coef=[F(x,D) for x in d['poly']]
    triples=[tuple(t) for t in d['triples']]
    mass=[F(x,D) for x in d['masses']]
    R=[[F(x,D) for x in row] for row in d['inverse']]
    if mutation=='balance':mass[0]=0
    base=[[C(),C(1),-w] for w in powers()]
    H=[s[k:]+s[:k] for k in range(3) for s in base]
    G=[[dot(x,y) for y in H] for x in H]
    assert all(G[i][i]==2 and all(G[i][j].norm2()==1 for j in range(i)) for i in range(9))
    # Row-phase-independent Gram invariants, cached for all ordered triples.
    tab={}
    for i,j,k in permutations(range(9),3):
        q=G[i][j]*G[j][k]*G[k][i];tab[i,j,k]=(q.a,q.b)
    def key(seq):return tuple(tab[seq[0],j,k] for j,k in combinations(seq[1:],2))
    keys={key(p) for p in permutations(range(7))}
    assert all(key(seven) in keys for seven in combinations(range(9),7))
    # For the reference seven, the common coordinate of the two complete
    # trines is e1 (index 1). The other test vector lies on the missing
    # coordinate plane, orthogonal to the seventh ray.
    T=H[6];central=next(i for i,v in enumerate(T) if v==0)
    x=[C(int(i==central)) for i in range(3)]
    y=list(T);j=next(i for i,v in enumerate(y) if v!=0);y[j]=-y[j]
    assert dot(T,y)==0 and dot(y,y)==2
    total=eye(0)
    for i,z in enumerate(H[:7]):
        P=proj(z)
        assert inner(x,P)==inner(y,P)  # y has norm sqrt(2)
        if i<6:total=add(total,P)
    assert total==add(eye(F(3,2)),sc(proj(x),F(3,2)))
    eps=F(1,10**9);columns=[];lo,hi=F('.7931284'),F('.7931285')
    for T in combinations(range(7),3):
        Z=[list(col) for col in zip(*(H[i] for i in T))]
        M=mul(Z,adj(Z));M2=mul(M,M);M3=mul(M2,M)
        # Singular distinct triples live in a plane. Nonsingular triples
        # have characteristic polynomial x^3 - 6x^2 + 9x - 3.
        char=add(sub(M3,sc(M2,6)),sc(M,9))
        if char==eye(0):
            assert not pd(M) and T not in triples
            continue
        assert char==eye(3) and pd(M)
        B=add(add(eye(coef[0]),sc(M,coef[1])),sc(M2,coef[2]))
        assert pd(B) and frob(sub(mul(M,mul(B,B)),eye()))<eps
        # B commutes with M, and ||B sqrt(M) - I|| <= eps. The trace
        # of B M differs from tr sqrt(M) by at most eps*sqrt(3*6).
        est=tr(mul(B,M))
        assert lo<((est-5*eps)**2/6-1)/2<((est+5*eps)**2/6-1)/2<hi
        if T not in triples:continue
        U=mul(B,Z)
        col=[F(1)]+[F(0)]*21
        for j,i in enumerate(T):
            z=H[i];inds=[k for k,val in enumerate(z) if val!=0]
            f=list(z);f[inds[0]]=-f[inds[0]]
            q=[x[j] for x in U];a=q[next(k for k in range(3) if k not in inds)];b=dot(f,q)
            cross=a*b.bar()
            col[1+3*i:4+3*i]=[2*a.norm2()-b.norm2(),cross.a,cross.b]
        columns.append((T,col))
    assert len(set(triples))==len(triples)==22 and len(columns)==22
    mat=list(zip(*(dict(columns)[T] for T in triples)))
    # ||Uhat-U|| <= eps. Each column outer-product error <=3 eps.
    # The first plane coordinate has operator dual trace norm 4 and each
    # cross coordinate has absolute error <=sqrt(2)*3 eps. Use 12 eps.
    err=22*12*eps
    def mnorm(M):return max(sum(map(abs,row)) for row in M)
    K=[[sum(a*b for a,b in zip(row,col)) for col in zip(*mat)] for row in R]
    eta=mnorm([[v-int(i==j) for j,v in enumerate(row)] for i,row in enumerate(K)])+mnorm(R)*err
    assert eta<1
    res=max(abs(int(i==0)-sum(a*b for a,b in zip(row,mass))) for i,row in enumerate(mat))
    rad=mnorm(R)*(res+err*max(map(abs,mass)))/(1-eta)
    assert min(mass)>rad
    # A true square system with exactly normalized, strictly positive solution
    # now exists. Zero plane bias gives equality at v_H on every used label.
    print('EXACT sharp unrestricted Hesse seven-ray lock lies strictly between',lo,'and',hi,
          '; attained by 22 optimal polar triples. Verified all 36 seven-subsets.')
