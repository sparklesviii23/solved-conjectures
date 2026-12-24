# Replay: python3 -I bo.py q n  -- all 4-algebra structures on F_q^n (commutative bilinear, (x^2)^2=0 for all x),
# Bernstein operators (Def. 2.1 of arXiv:2203.13627) and classes under Def. 2.10. Reports violations of Question 3.
import itertools, sys
q,n=int(sys.argv[1]),int(sys.argv[2])
vecs=list(itertools.product(range(q),repeat=n))
pairs=[(i,j) for i in range(n) for j in range(i,n)]
def mk(table):
    def mul(x,y):
        r=[0]*n
        for (i,j),c in table.items():
            if i==j: co=x[i]*y[i]
            else: co=x[i]*y[j]+x[j]*y[i]
            if co:
                for k in range(n): r[k]=(r[k]+co*c[k])%q
        return tuple(r)
    return mul
def matvec(M,x): return tuple(sum(M[i][j]*x[j] for j in range(n))%q for i in range(n))
def matmul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(n))%q for j in range(n)) for i in range(n))
mats=[tuple(tuple(r) for r in itertools.product(range(q),repeat=n)) for _ in [0]]
allM=[tuple(rows) for rows in itertools.product(list(itertools.product(range(q),repeat=n)),repeat=n)]
def det(M):
    if n==2: return (M[0][0]*M[1][1]-M[0][1]*M[1][0])%q
    if n==3:
        a=M; return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))%q
GL=[M for M in allM if det(M)]
def inv(M):
    a=M; d=det(M); di=pow(d,-1,q)
    if n==2: return ((a[1][1]*di%q,(-a[0][1])*di%q),((-a[1][0])*di%q,a[0][0]*di%q))
    C=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m=[[a[r][c] for c in range(3) if c!=j] for r in range(3) if r!=i]
            C[j][i]=((-1)**(i+j)*(m[0][0]*m[1][1]-m[0][1]*m[1][0]))*di%q
    return tuple(tuple(r) for r in C)
idem=[M for M in allM if matmul(M,M)==M]
GLinv={M:inv(M) for M in GL}
inv2=pow(2,-1,q)
seen_alg=set(); worst=None; viol=[]
coeffs=list(itertools.product(range(q),repeat=n))
CH=[tuple(tuple((c//3**k)%3 for k in range(n)) for c in map(int,l.split())) for l in open(sys.argv[3])] if len(sys.argv)>3 else itertools.product(coeffs,repeat=len(pairs))
for choice in CH:
    table=dict(zip(pairs,choice)); mul=mk(table)
    if any(mul(mul(x,x),mul(x,x))!=(0,)*n for x in vecs): continue
    sig=tuple(tuple(mul(a,b) for b in vecs) for a in vecs)
    # canonical form under GL to skip isomorphic algebras
    key=choice if len(sys.argv)>3 else min(tuple(tuple(matvec(GLinv[f],mul(matvec(f,a),matvec(f,b))) for b in vecs) for a in vecs) for f in GL)
    if key in seen_alg: continue
    seen_alg.add(key)
    BO=[O for O in idem if all(mul(mul(x,x),matvec(O,x))==(0,)*n for x in vecs) and
        all(tuple((u+w)%q for u,w in zip(mul(matvec(O,x),matvec(O,y)),matvec(O,mul(x,y))))==mul(x,y) for x in vecs for y in vecs)]
    Aut=[f for f in GL if all(matvec(f,mul(x,y))==mul(matvec(f,x),matvec(f,y)) for x in vecs for y in vecs)]
    BOs=set(BO); parent={O:O for O in BO}
    def find(a):
        while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
        return a
    for O in BO:
        for f in Aut:
            C=matmul(matmul(f,O),GLinv[f])
            for v in vecs:
                # O' = C - 2 L_v as matrix: columns O'(e_j)
                cols=[]
                for j in range(n):
                    e=tuple(int(i==j) for i in range(n))
                    cols.append(tuple((a-2*b)%q for a,b in zip(matvec(C,e),mul(e,v))))
                Op=tuple(tuple(cols[j][i] for j in range(n)) for i in range(n))
                if Op in BOs and matvec(Op,v)==tuple((a-b)%q for a,b in zip(v,mul(v,v))):
                    parent[find(Op)]=find(O)
    ncls=len({find(O) for O in BO})
    if ncls==0 or ncls>n+1: viol.append((ncls,table))
    print('alg',len(seen_alg),'nonzero products' ,sum(1 for c in choice if any(c)),'|BO|',len(BO),'|Aut|',len(Aut),'classes',ncls)
print('q',q,'n',n,'iso classes of 4-algebras',len(seen_alg),'violations',viol[:3])
