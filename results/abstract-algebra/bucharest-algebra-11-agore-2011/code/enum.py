# ALGEBRA-11: over F_2, dim V = 2. Enumerate all Omega in End(V⊗V) (4x4 over F_2) with
# QYBE  O12 O13 O23 = O23 O13 O12  and O^3 = O; compare with the set of Omega of form (17).
# By the descent argument in notes.md, form (17) on V <=> exists iso V = N⊗A with
# Omega(n a ⊗ m b) = m ⊗ n b a  (N = coinvariants). For dim V = 2: (dimN,dimA) = (2,1) -> flip;
# (1,2): A a 2-dim unital F_2-algebra, Omega(a⊗b) = 1⊗ba transported by any linear iso A -> V.
import itertools
p=2; d=2; D=d*d
def idx2(i,j): return i*d+j
def idx3(i,j,k): return (i*d+j)*d+k
def matmul(A,B,n):
    return tuple(tuple(sum(A[i][t]*B[t][j] for t in range(n))%p for j in range(n)) for i in range(n))
def lift(O,pos):
    # O acts on V⊗V (index (a,b)) placed at tensor positions pos=(x,y) in V^{⊗3}
    n=d**3; M=[[0]*n for _ in range(n)]
    for i,j,k in itertools.product(range(d),repeat=3):
        src=[i,j,k]; a,b=src[pos[0]],src[pos[1]]
        col=idx3(i,j,k)
        for a2 in range(d):
            for b2 in range(d):
                c=O[idx2(a2,b2)][idx2(a,b)]
                if c:
                    t=src[:]; t[pos[0]]=a2; t[pos[1]]=b2
                    M[idx3(*t)][col]=(M[idx3(*t)][col]+c)%p
    return tuple(tuple(r) for r in M)
sols=set()
for bits in range(1<<(D*D)):
    O=tuple(tuple((bits>>(r*D+c))&1 for c in range(D)) for r in range(D))
    O3=matmul(matmul(O,O,D),O,D)
    if O3!=O: continue
    n=d**3
    L12,L13,L23=lift(O,(0,1)),lift(O,(0,2)),lift(O,(1,2))
    if matmul(matmul(L12,L13,n),L23,n)==matmul(matmul(L23,L13,n),L12,n): sols.add(O)
print("QYBE & O^3=O solutions on F_2^2:",len(sols))
# realizable ones
real=set()
flip=tuple(tuple(int(r==idx2(j,i)) for r in range(D)) for (i,j) in [(c//d,c%d) for c in range(D)])
flip=tuple(tuple(flip[c][r] for c in range(D)) for r in range(D))
real.add(flip)
# 2-dim unital algebras over F_2: basis {1,x}, x^2 = s*1 + t*x
GL=[g for g in itertools.product(range(2),repeat=4) if (g[0]*g[3]-g[1]*g[2])%2]
for s,t in itertools.product(range(2),repeat=2):
    def amul(u,v):  # u=(u0,u1) = u0*1+u1*x
        c0=u[0]*v[0]+u[1]*v[1]*s; c1=u[0]*v[1]+u[1]*v[0]+u[1]*v[1]*t
        return (c0%2,c1%2)
    for g in GL:  # theta: A -> V, columns images of 1, x
        th=lambda u:((g[0]*u[0]+g[1]*u[1])%2,(g[2]*u[0]+g[3]*u[1])%2)
        gi=[[g[3],g[1]],[g[2],g[0]]]  # inverse mod 2 (det=1)
        thi=lambda v:((gi[0][0]*v[0]+gi[0][1]*v[1])%2,(gi[1][0]*v[0]+gi[1][1]*v[1])%2)
        M=[[0]*D for _ in range(D)]
        for i in range(d):
            for j in range(d):
                v=[0,0];v[i]=1; w=[0,0];w[j]=1
                a=thi(v); b=thi(w)
                one=th((1,0)); ba=th(amul(b,a))
                for r1 in range(d):
                    for r2 in range(d):
                        M[idx2(r1,r2)][idx2(i,j)]=(M[idx2(r1,r2)][idx2(i,j)]+one[r1]*ba[r2])%2
        real.add(tuple(tuple(r) for r in M))
print("form-(17) Omegas:",len(real),"all among solutions:",real<=sols)
zero=tuple(tuple(0 for _ in range(D)) for _ in range(D))
print("zero is a solution:",zero in sols,"; zero realizable:",zero in real)
print("non-realizable solutions:",len(sols-real))
