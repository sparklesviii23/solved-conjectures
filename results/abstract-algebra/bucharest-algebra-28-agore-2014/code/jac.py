# Search: commutative Artinian A = k[x,y]/(x^a, y^b) with Jacobi bracket [f,g] = P(f_x g_y - f_y g_x) + f E(g) - g E(f).
# Test: A Frobenius assoc (always, complete intersection), Lie-Frobenius (nondeg invariant form), Jacobi-Frobenius (nondeg integral).
import sys, random, itertools
PR=1000003
def run(a,b,trials,seed):
    random.seed(seed)
    basis=[(i,j) for i in range(a) for j in range(b)]; n=len(basis); idx={m:k for k,m in enumerate(basis)}
    def mul(f,g):
        r={}
        for (i,j),c in f.items():
            for (k,l),d in g.items():
                if i+k<a and j+l<b: r[(i+k,j+l)]=(r.get((i+k,j+l),0)+c*d)%PR
        return {m:c for m,c in r.items() if c}
    def dx(f): return {(i-1,j):c*i%PR for (i,j),c in f.items() if i>0}
    def dy(f): return {(i,j-1):c*j%PR for (i,j),c in f.items() if j>0}
    def add(*fs):
        r={}
        for s,f in fs:
            for m,c in f.items(): r[m]=(r.get(m,0)+s*c)%PR
        return {m:c for m,c in r.items() if c}
    mons=[(i,j) for i in range(3) for j in range(3)]
    def rnd(): return {m:random.choice([-1,0,0,1]) % PR for m in mons if random.random()<0.35}
    found=[]
    for t in range(trials):
        P,p,q=rnd(),rnd(),rnd()
        P={m:c for m,c in P.items() if c}; p={m:c for m,c in p.items() if c}; q={m:c for m,c in q.items() if c}
        # well-definedness on polynomial ring then truncation: need E(x^a), E(y^b), Lambda(x^a,.), Lambda(y^b,.) in ideal.
        # Check via truncated arithmetic on representatives of degree < a+1, b+1: emulate with exact polynomials.
        def E_full(f):  # f as polynomial dict without truncation
            return polyadd(polymul(p,pdx(f)),polymul(q,pdy(f)))
        def L_full(f,g):
            return polymul(P,polyadd(polymul(pdx(f),pdy(g)),polymul(pdx(g),pdy(f)),s2=-1))
        ok=True
        for h in ({(a,0):1},{(0,b):1}):
            for v in (E_full(h),L_full(h,{(1,0):1}),L_full(h,{(0,1):1})):
                if any(i<a and j<b for (i,j),c in v.items() if c%PR): ok=False
        if not ok: continue
        def E(f): return add((1,mul(p,dx(f))),(1,mul(q,dy(f))))
        def br(f,g):
            lam=mul(P,add((1,mul(dx(f),dy(g))),(-1,mul(dy(f),dx(g)))))
            return add((1,lam),(1,mul(f,E(g))),(-1,mul(g,E(f))))
        e=[{m:1} for m in basis]
        T=[[br(e[i],e[j]) for j in range(n)] for i in range(n)]
        if all(not T[i][j] for i in range(n) for j in range(n)): continue
        # Jacobi identity
        def brv(f,g):
            r={}
            for m1,c1 in f.items():
                for m2,c2 in g.items():
                    for m,c in T[idx[m1]][idx[m2]].items(): r[m]=(r.get(m,0)+c1*c2*c)%PR
            return {m:c for m,c in r.items() if c}
        jac=all(not add((1,brv(T[i][j],e[k])),(1,brv(T[j][k],e[i])),(1,brv(T[k][i],e[j]))) for i in range(n) for j in range(n) for k in range(n))
        if not jac: continue
        M=[[mul(e[i],e[j]) for j in range(n)] for i in range(n)]
        # Lie-invariant forms: B([ei,ej],ek) = B(ei,[ej,ek]); unknown B[u][v], index u*n+v
        def space(conds_fn):
            rows=[]
            for i in range(n):
                for j in range(n):
                    for k in range(n):
                        rows.append(conds_fn(i,j,k))
            return nullspace(rows,n*n)
        def lie(i,j,k):
            r=[0]*(n*n)
            for m,c in T[i][j].items(): r[idx[m]*n+k]=(r[idx[m]*n+k]+c)%PR
            for m,c in T[j][k].items(): r[i*n+idx[m]]=(r[i*n+idx[m]]-c)%PR
            return r
        def ass(i,j,k):
            r=[0]*(n*n)
            for m,c in M[i][j].items(): r[idx[m]*n+k]=(r[idx[m]*n+k]+c)%PR
            for m,c in M[j][k].items(): r[i*n+idx[m]]=(r[i*n+idx[m]]-c)%PR
            return r
        SL=space(lie); SA=space(ass)
        def both(i,j,k): return None
        SB=nullspace([lie(i,j,k) for i in range(n) for j in range(n) for k in range(n)]+[ass(i,j,k) for i in range(n) for j in range(n) for k in range(n)],n*n)
        ndL=gen_nondeg(SL,n); ndA=gen_nondeg(SA,n); ndB=gen_nondeg(SB,n)
        if ndL and ndA and not ndB:
            found.append((P,p,q)); print('FOUND a,b',a,b,'P',P,'E=',p,'d/dx +',q,'d/dy','dims',len(SL),len(SA),len(SB)); sys.stdout.flush()
            if len(found)>=3: return found
    return found
def polymul(f,g):
    r={}
    for (i,j),c in f.items():
        for (k,l),d in g.items(): r[(i+k,j+l)]=r.get((i+k,j+l),0)+c*d
    return {m:c for m,c in r.items() if c}
def polyadd(f,g,s2=1):
    r=dict(f)
    for m,c in g.items(): r[m]=r.get(m,0)+s2*c
    return {m:c for m,c in r.items() if c}
def pdx(f): return {(i-1,j):c*i for (i,j),c in f.items() if i>0}
def pdy(f): return {(i,j-1):c*j for (i,j),c in f.items() if j>0}
def nullspace(rows,N):
    rows=[r[:] for r in rows if any(r)]
    piv=[];R=[]
    for r in rows:
        for (pc,pr) in zip(piv,R):
            if r[pc]: f=r[pc]; r=[(x-f*y)%PR for x,y in zip(r,pr)]
        nz=next((c for c in range(N) if r[c]),None)
        if nz is None: continue
        inv=pow(r[nz],PR-2,PR); r=[x*inv%PR for x in r]
        for k in range(len(R)):
            if R[k][nz]: f=R[k][nz]; R[k]=[(x-f*y)%PR for x,y in zip(R[k],r)]
        piv.append(nz); R.append(r)
    free=[c for c in range(N) if c not in piv]; basis=[]
    for fc in free:
        v=[0]*N; v[fc]=1
        for pc,pr in zip(piv,R): v[pc]=(-pr[fc])%PR
        basis.append(v)
    return basis
def det(Mx):
    Mx=[r[:] for r in Mx]; n=len(Mx); d=1
    for c in range(n):
        pr=next((r for r in range(c,n) if Mx[r][c]),None)
        if pr is None: return 0
        if pr!=c: Mx[c],Mx[pr]=Mx[pr],Mx[c]; d=-d
        d=d*Mx[c][c]%PR; inv=pow(Mx[c][c],PR-2,PR)
        for r in range(c+1,n):
            if Mx[r][c]:
                f=Mx[r][c]*inv%PR; Mx[r]=[(x-f*y)%PR for x,y in zip(Mx[r],Mx[c])]
    return d%PR
def gen_nondeg(S,n):
    if not S: return False
    for _ in range(3):
        v=[0]*(n*n)
        for b in S:
            c=random.randrange(PR); v=[(x+c*y)%PR for x,y in zip(v,b)]
        if det([v[i*n:(i+1)*n] for i in range(n)]): return True
    return False
if __name__=='__main__':
    a,b,tr,sd=map(int,sys.argv[1:5])
    f=run(a,b,tr,sd); print('done',a,b,'found',len(f))
