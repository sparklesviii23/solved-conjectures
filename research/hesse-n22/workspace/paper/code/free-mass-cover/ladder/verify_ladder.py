"""Exact qutrit Hesse support size and lower-visibility radii. Python stdlib only."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd


# Real field Z[x], x^3=9x+9, x the root in (3,4).
O=(0,0,0)
U=(1,0,0)
X=(0,1,0)
def add(a,b):
    return tuple(i+j for i,j in zip(a,b))
def scale(n,a):
    return tuple(n*i for i in a)
def sub(a,b):
    return add(a,scale(-1,b))
def prod(a,b):
    v=[0]*5
    for i in range(3):
        for j in range(3):
            v[i+j]+=a[i]*b[j]
    for i in (4,3):
        v[i-3]+=9*v[i]
        v[i-2]+=9*v[i]
    return tuple(v[:3])
def primitive(A):
    g=0
    for a in A:
        for b in a:
            g=gcd(g,b)
    return [tuple(b//g for b in a) for a in A]
# Complex entries represented by a + b*omega.
Z=(O,O)
one=(U,O)
def plus(a,b):
    return add(a[0],b[0]),add(a[1],b[1])
def minus(a,b):
    return sub(a[0],b[0]),sub(a[1],b[1])
def times(a,b):
    h=prod(a[1],b[1])
    return sub(prod(a[0],b[0]),h),sub(add(prod(a[0],b[1]),prod(a[1],b[0])),h)
def conj(a):
    return sub(a[0],a[1]),scale(-1,a[1])
def tsum(seq):
    a=Z
    for b in seq:
        a=plus(a,b)
    return a
def mat(f):
    return [[f(i,j) for j in range(3)] for i in range(3)]
def mm(A,B):
    return mat(lambda i,j:tsum(times(A[i][k],B[k][j]) for k in range(3)))
def star(A):
    return mat(lambda i,j:conj(A[j][i]))
def adj(A):
    def minor(i,j):
        a,b=[h for h in range(3) if h!=j]
        c,d=[h for h in range(3) if h!=i]
        v=minus(times(A[a][c],A[b][d]),times(A[a][d],A[b][c]))
        return v if (i+j)%2==0 else minus(Z,v)
    return mat(minor)
def affine(A,r,s):
    return mat(lambda i,j:plus(times((r,O),A[i][j]),(s if i==j else O,O)))
def outer(x):
    return mat(lambda i,j:times(x[i],conj(x[j])))

EIS=(one,(O,U),(scale(-1,U),scale(-1,U)))
def ray(i):
    a,b=divmod(i,3)
    return [Z if j==a else times(((U if (j-a)%3==1 else scale(-1,U)),O),EIS[j*b%3]) for j in range(3)]

def polar_imbalances(T):
    # Unnormalized columns, scalar common to every attaining triple.
    V=mat(lambda i,j:ray(T[j])[i])
    G=mm(star(V),V)
    A=affine(G,scale(3,U),(-9,0,2))
    B=affine(G,scale(2,X),scale(3,U))
    W=mm(V,mm(A,adj(B)))
    norms=[tsum(times(W[r][j],conj(W[r][j])) for r in range(3)) for j in range(3)]
    assert norms[0]==norms[1]==norms[2] and norms[0][1]==O
    out={}
    for i,label in enumerate(T):
        D=affine(outer(ray(label)),scale(-1,U),scale(2,U))
        w=[tsum(times(D[r][s],W[s][i]) for s in range(3)) for r in range(3)]
        ww=outer(w);n=tsum(ww[r][r] for r in range(3))
        # Four times ww* minus tr(ww*) times 2Q is a traceless compression.
        C=mat(lambda r,s:minus(times((scale(4,U),O),ww[r][s]),times(n,D[r][s])))
        assert tsum(C[r][r] for r in range(3))==Z
        out[label]=C
    return norms[0],out

def area(T):
    (a,b),(c,d),(e,f)=map(lambda i:divmod(i,3),T)
    return ((c-a)*(f-b)-(d-b)*(e-a))%3
TRIPLES=[T for T in combinations(range(9),3) if area(T)]

# Evaluating a minor at a prime proves that its integral polynomial class is nonzero.
P=109
def modreal(a):
    return sum(b*13**i for i,b in enumerate(a))%P
assert pow(13,3,P)==(9*13+9)%P and (45*45+45+1)%P==0
def modcomplex(z):
    return (modreal(z[0])+45*modreal(z[1]))%P

def pivot_rows(rows):
    echelon={}
    chosen=[]
    for i,row in enumerate(rows):
        r=list(row)
        for j,pivot in sorted(echelon.items()):
            b=r[j]
            if b:
                r=[(x-b*y)%P for x,y in zip(r,pivot)]
        j=next((h for h,x in enumerate(r) if x%P),None)
        if j is None:continue
        y=pow(r[j],-1,P)
        echelon[j]=[x*y%P for x in r]
        chosen.append(i)
    return chosen

def aff(m,k):
    a,b=divmod(k,3);x,y,z,w,r,s=m
    return 3*((x*a+y*b+r)%3)+(z*a+w*b+s)%3
GA=[m for m in product(range(3),repeat=6) if (m[0]*m[3]-m[1]*m[2])%3]
def act(m,T):
    return tuple(sorted(aff(m,i) for i in T))

def det(A):
    if len(A)==1:return A[0][0]
    v=O
    for j,a in enumerate(A[0]):
        b=prod(a,det([r[:j]+r[j+1:] for r in A[1:]]))
        v=add(v,b) if j%2==0 else sub(v,b)
    return v

def poly_bound(a,lo,hi):
    return sum((lo**i if b>=0 else hi**i)*b for i,b in enumerate(a))
def isolator():
    lo,hi=F(3),F(4)
    for _ in range(170):
        m=(lo+hi)/2
        if m**3>9*m+9:hi=m
        else:lo=m
    return lo,hi

def rat(q):
    return (F(q),0,0)
def times_r(q,z):
    return (scale(q,z[0]),scale(q,z[1]))
def scalar(z):
    assert z[1]==O and z[0][1:]==(0,0)
    return z[0][0]
def tr(A):
    return scalar(tsum(A[i][i] for i in range(3)))
def pack(data):
    A=mat(lambda i,j:Z)
    for (i,j),(a,b) in zip(combinations_with_diag(),data):
        A[i][j]=((a,0,0),(b,0,0))
        A[j][i]=conj(A[i][j])
    return A
def combinations_with_diag():
    return [(i,j) for i in range(3) for j in range(i,3)]
def positive(A):
    assert A==star(A)
    det3=tsum(times(A[0][i],adj(A)[i][0]) for i in range(3))
    assert min(scalar(A[0][0]),scalar(minus(times(A[0][0],A[1][1]),times(A[0][1],A[1][0]))),scalar(det3))>0
def proj(z):
    A=outer(z)
    return affine(A,rat(1/F(tr(A))),O)

def basis_for_seeds(a,b):
    u=[((s,0,0),(t,0,0)) for s,t in a]
    w=[((s,0,0),(t,0,0)) for s,t in b]
    E=proj(u);C=affine(E,scale(-1,U),U)
    V=proj([tsum(times(C[r][s],w[s]) for s in range(3)) for r in range(3)])
    W=mat(lambda r,s:minus(C[r][s],V[r][s]))
    for N in (E,V,W):
        assert N==star(N) and mm(N,N)==N and tr(N)==1
    return E,V,W

def all_pattern_bounds():
    import json
    from pathlib import Path
    data=json.loads(Path(__file__).with_name('subset-certificates.json').read_text())
    seen={4:set(),5:set()}
    for entry in data['upper']:
        J=tuple(entry['labels']);v=F(entry['v']);alpha=(1-v)/3;A={}
        assert (len(J),v) in [(4,F(782,1000)),(5,F(792,1000))]
        for j,packed in zip(J,entry['costs'],strict=True):
            Q=affine(proj(ray(j)),scale(-1,U),U)
            B=pack(packed);positive(B)
            A[j]=mm(Q,mm(B,Q))
            assert tr(A[j])>0
        for a,b in permutations(J,2):
            # min cost when assigning a twice and b once
            c=tr(A[a])-alpha*(2*tr(A[a])+tr(A[b]))
            positive(affine(mat(lambda i,j:minus(A[b][i][j],A[a][i][j])),U,rat(c)))
        singles=set(combinations(J,3));assert len(singles)==len(entry['duals'])
        for t,y,ts in entry['duals']:
            singles.remove(tuple(t))
            Y=pack(y);tvals=[0]+ts
            for j,sj in zip(t,tvals,strict=True):
                positive(affine(mat(lambda r,s:minus(A[j][r][s],Y[r][s])),U,rat(-sj)))
            assert tr(Y)+sum(ts)>alpha*sum(tr(A[j]) for j in t)
        assert not singles
        seen[len(J)].update(act(m,J) for m in GA)
    assert len(seen[4])==126 and len(seen[5])==126
    print('All 126 supports of four fail at 0.782 and all 126 supports of five at 0.792.')

    # The scale on all output effects cancels in their compression inequalities.
    Fout={i:mat(lambda r,s:Z) for i in range(5)}
    total=0
    for row in data['five']:
        labels=row['t'];a,b=row['ab'];p=row['w']
        assert p>0
        total+=p
        for j,N in zip(labels,basis_for_seeds(a,b),strict=True):
            Fout[j]=mat(lambda r,s:plus(Fout[j][r][s],times_r(p,N[r][s])))
    assert mat(lambda r,s:tsum(M[r][s] for M in Fout.values()))==mat(lambda r,s:times_r(total,one) if r==s else Z)
    for j,M in Fout.items():
        Q=affine(proj(ray(j)),scale(-1,U),U)
        positive(affine(mm(Q,mm(M,Q)),scale(-1,U),rat(F(7,100)*tr(M))))
    assert len({act(m,tuple(range(5))) for m in GA})==72
    print('Nine actual bases work at 0.790 on each of 72 Hesse five-ray supports.')


def four_noise_ceiling():
    # The matrices dominate the four signal rays even against arbitrary POVMs.
    capdata=[
        ((0,1,2,3),[[6034888,0],[0,0],[-2432248,0],[9637487,0],[0,0],[11371146,0]]),
        ((0,1,3,4),[[8140223,0],[0,-195777],[-1785467,-1785467],[8140223,0],[0,1785467],[11515380,0]])]
    seen=set();b=F(82,100)
    for T,entries in capdata:
        Y=affine(pack(entries),rat(F(1,10**7)),O)
        for j in T:
            Pj=proj(ray(j))
            positive(mat(lambda r,s:minus(Y[r][s],Pj[r][s])))
        assert b*(tr(Y)-1)/2 < F(72963,100000)
        seen.update(act(m,T) for m in GA)
    assert len(seen)==126
    print('Any mixture of 0.82-depolarized four-label POVMs on Hesse is capped below 0.72963.')

def fallback():
    # A complex Hermitian matrix is packed in the upper triangle in
    # Eisenstein coordinates. The common scale on B_i and Y cancels.
    Bs=[
        [(23971,0),(11670,8735),(11670,8735),(5181,0),(4181,0),(5181,0)],
        [(23971,0),(8734,11670),(2936,-8734),(5181,0),(-4181,-4181),(5181,0)],
        [(16852,0),(2937,2937),(15852,0),(629,0),(0,-2937),(16852,0)]]
    Y=pack([(9019,0),(3869,3870),(8995,0),(-3845,0),(0,-5125),(-5102,0)])
    assert tr(Y)>0
    J=(0,1,3)
    for j,packed in zip(J,Bs):
        Q=affine(proj(ray(j)),scale(-1,U),U)
        B=pack(packed);positive(B)
        A=mm(Q,mm(B,Q))
        M=affine(A,U,rat(-F(1,8)*tr(A)))
        positive(mat(lambda a,b:minus(M[a][b],Y[a][b])))
    # All 72 noncollinear triples are unitary or antiunitary images of J.
    assert len({act(m,J) for m in GA})==72
    print('Every Hesse triple fails the free-mass compression test already at 5/8.')

    # Round two generating rays per basis, then orthogonalize exactly.
    seeds={
      (0,1,3): [[(42813,-20275),(-108937,-54850),(100000,0)],[(22354,-15804),(100000,0),(36780,-52616)]],
      (0,1,4): [[(-22354,-38158),(100000,0),(-52616,36780)],[(-20275,42813),(108937,54087),(100000,0)]],
      (0,3,4): [[(-9509,-14465),(100000,0),(-45241,7236)],[(-54085,54850),(63091,20275),(100000,0)]],
      (1,3,4): [[(9509,-4955),(100000,0),(7236,-45241)],[(100000,0),(15806,38150),(-89396,-36783)]]}
    four=(0,1,3,4)
    outputs={j:mat(lambda r,s:Z) for j in four}
    I=mat(lambda r,s:one if r==s else Z)
    for labels,(a,b) in seeds.items():
        for j,N in zip(labels,basis_for_seeds(a,b),strict=True):
            outputs[j]=mat(lambda r,s:plus(outputs[j][r][s],times_r(F(1,4),N[r][s])))
    assert mat(lambda r,s:tsum(outputs[i][r][s] for i in four))==I
    # Bound both the complement spectral maximum and the cross term
    # after trace normalization. These bounds allow perturbing each ray.
    v=F(781,1000);gap=F(227,1000)
    for i,R in outputs.items():
        N=affine(R,rat(1/F(tr(R))),O);Pj=proj(ray(i));Q=affine(Pj,scale(-1,U),U)
        positive(affine(mm(Q,mm(N,Q)),scale(-1,U),rat((1-v)/3)))
        B=mm(Q,mm(N,Pj))
        assert tr(mm(B,star(B)))<gap**2
    for floor,r in [(F(3,4),F(215,10000)),(F(7,10),F(52,1000))]:
        assert (1-v)/3+2*gap*r+r*r < (1-floor)/3
    assert len({act(m,four) for m in GA})==54
    print('Every Hesse four-cap admits a four-basis certificate at 0.781.')
    print('Its certificate accepts independent ray errors 0.0215 at 0.75 and 0.052 at 0.70.')


def main():
    fallback()
    four_noise_ceiling()
    all_pattern_bounds()
    norms=[];imb={}
    for T in TRIPLES:
        norm,imb[T]=polar_imbalances(T)
        norms.append(norm)
    assert len(TRIPLES)==72 and len(set(norms))==1
    flat=lambda T,j,r,s: imb[T][j][r][s] if j in T else Z
    mod={T:[modcomplex(flat(T,j,r,s)) for j in range(9) for r in range(3) for s in range(3)] for T in TRIPLES}
    for n in [5,6]:
        blocked=0
        for J in combinations(range(9),n):
            K=[T for T in TRIPLES if set(T)<=set(J)]
            rank=len(pivot_rows(zip(*(mod[T] for T in K))))
            if n==5 or not area(tuple(sorted(set(range(9))-set(J)))):
                assert rank==len(K)
                blocked+=1
        print('Full-column-rank excluded supports of size',n,':',blocked)
        assert blocked=={5:126,6:12}[n]
    C=(0,1,3);J=tuple(sorted(set(range(9))-set(C)))
    stab=[m for m in GA if act(m,C)==C]
    K={T for T in TRIPLES if set(T)<=set(J)};orbits=[]
    while K:
        t=min(K)
        o={act(m,t) for m in stab}
        orbits.append(sorted(o));K-=o
    assert len(orbits)==5
    # Aggregate the symmetries merely to guess a short weight vector. The full
    # equations for every subset will be checked without any symmetry assumption.
    rows=[]
    for j,r,s,l in product(J,range(3),range(3),range(2)):
        rows.append([tsum(flat(T,j,r,s) for T in o)[l] for o in orbits])
    rr=pivot_rows([list(map(modreal,row)) for row in rows])
    assert len(rr)==4
    A=[rows[i] for i in rr]
    w=primitive([scale((-1)**j,det([row[:j]+row[j+1:] for row in A])) for j in range(5)])
    lo,hi=isolator()
    if poly_bound(w[0],lo,hi)<0:w=[scale(-1,a) for a in w]
    assert all(poly_bound(a,lo,hi)>0 for a in w)
    def verify(combo):
        for j in range(9):
            pairs=[(a,imb[T][j]) for T,a in combo if j in T]
            for r,s in product(range(3),repeat=2):
                assert tsum(times((a,O),M[r][s]) for a,M in pairs)==Z
    base=[(t,a) for a,o in zip(w,orbits) for t in o]
    seen=set()
    for m in GA:
        D=act(m,C)
        if D not in seen:
            seen.add(D)
            verify([(act(m,t),a) for t,a in base])
    assert len(seen)==72
    print('Exact strictly positive polar mixtures on 72 six-ray supports.')
    print('Orbit sizes',[len(o) for o in orbits],'; per-atom weights as coefficients in 1,x,x^2',w)
    # Diagonal magnitudes of the polar columns equal s/3, s=sqrt(6)*x/3.
    # t_H=(2*x^2/9-1)/2 from the total isotropic score.
    thlo=(2*lo*lo/9-1)/2
    thhi=(2*hi*hi/9-1)/2
    assert F(7931284,10**7)<thlo<thhi<F(7931285,10**7)
    for v,r in [(F(3,4),F(134,1000)),(F(7,10),F(197,1000))]:
        assert 3*thhi*r*r<thlo-v
    print('Nine-ray coordinatewise projector radii at 0.75 and 0.70 exceed 0.134 and 0.197.')
if __name__=='__main__':
    main()
