# Counterexample search among E = coker(A->B) and E = ker(B->C), A,B,C direct sums of
# Omega^k(k+1) (0<=k<=n-1) on P^n, maps = contractions by random elements of Lambda^{a-b} W
# over F_p.  Numerical filters: c1(E)=n-1, rank>0, Hall-type rank conditions.
# Tests at random points: (coker) injectivity of A_x->B_x; (ker) surjectivity of B_x->C_x and
# global generation H^0(E)->E_x.  Window cohomology of any such bundle is computed by Bott (see answer_r2.md).
import sys, itertools, random
from math import comb
import numpy as np
P=32003
n=int(sys.argv[1]); maxsz=int(sys.argv[2]); trials=int(sys.argv[3]) if len(sys.argv)>3 else 2
N=n+1
subsets={k:list(itertools.combinations(range(N),k)) for k in range(N+1)}
index={k:{s:i for i,s in enumerate(subsets[k])} for k in range(N+1)}
def rank_mod(M):
    M=M.copy()%P; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i,c]: piv=i;break
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; inv=pow(int(M[r,c]),P-2,P); M[r]=(M[r]*inv)%P
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%P
        r+=1
        if r==rows: break
    return r
def contract_matrix(xi_deg, xi, a):
    # contraction by xi in Lambda^{xi_deg} W : Lambda^a W* -> Lambda^{a-xi_deg} W*, xi dict subset->coef
    b=a-xi_deg; M=np.zeros((len(subsets[b]),len(subsets[a])),dtype=np.int64)
    for j,S in enumerate(subsets[a]):
        for T,cf in xi.items():
            if set(T)<=set(S):
                rest=tuple(x for x in S if x not in T)
                # sign of moving T to front of S
                perm=list(T)+list(rest); inv=sum(1 for i in range(len(perm)) for k in range(i+1,len(perm)) if perm[i]>perm[k])
                M[index[b][rest],j]=(M[index[b][rest],j]+cf*(-1)**inv)%P
    return M
def rand_xi(d): return {T:random.randrange(P) for T in subsets[d]}
def fiber_basis(k, v):
    # basis of Lambda^k(v^perp) inside Lambda^k W* : kernel of contraction by v (as Lambda^1 element)
    C=contract_matrix(1,{(i,):int(v[i]) for i in range(N) if v[i]},k) if k>0 else np.zeros((0,1),dtype=np.int64)
    # kernel mod P
    return nullspace(C, len(subsets[k]))
def nullspace(C, ncols):
    if C.shape[0]==0: return np.eye(ncols,dtype=np.int64)
    M=C.copy()%P; rows=M.shape[0]; pivcols=[]; r=0
    for c in range(ncols):
        piv=None
        for i in range(r,rows):
            if M[i,c]: piv=i;break
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; inv=pow(int(M[r,c]),P-2,P); M[r]=(M[r]*inv)%P
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%P
        pivcols.append(c); r+=1
        if r==rows: break
    free=[c for c in range(ncols) if c not in pivcols]; B=[]
    for f in free:
        x=np.zeros(ncols,dtype=np.int64); x[f]=1
        for i,pc in enumerate(pivcols): x[pc]=(-M[i,f])%P
        B.append(x)
    return np.array(B,dtype=np.int64).T if B else np.zeros((ncols,0),dtype=np.int64)
c1=[comb(n-1,k) for k in range(n)]; rk=[comb(n,k) for k in range(n)]
def msets(sz):
    for s in range(0,sz+1):
        for m in itertools.combinations_with_replacement(range(n),s): yield m
def window(B_in, A_in, kind):
    # nonzero intermediate cohomology (i,s) predicted by Bott for a bundle of this shape
    W=set()
    if kind=='coker':
        for b in B_in:
            if 1<=b<=n-2: W.add((b,-b-1))
        for a in A_in:
            if 2<=a<=n-1: W.add((a-1,-a-1))
    else:
        for b in B_in:
            if 1<=b<=n-2: W.add((b,-b-1))
        for c in A_in:
            if 1<=c<=n-3: W.add((c+1,-c-1))
    return W
def connected(src,tgt):
    nodes=[('s',i) for i in range(len(src))]+[('t',j) for j in range(len(tgt))]
    if not nodes: return False
    adj={x:set() for x in nodes}
    for i,a in enumerate(src):
        for j,b in enumerate(tgt):
            if a>b: adj[('s',i)].add(('t',j)); adj[('t',j)].add(('s',i))
    seen={nodes[0]}; st=[nodes[0]]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==len(nodes)
cands=[]
for B in msets(maxsz):
    if not B: continue
    for A in msets(maxsz):
        if set(A)&set(B): continue
        # coker shape: A -> B, a>b components
        cA=sum(c1[a] for a in A); cB=sum(c1[b] for b in B); rA=sum(rk[a] for a in A); rB=sum(rk[b] for b in B)
        if A and cB-cA==n-1 and rB>rA and all(sum(rk[a] for a in A if a<=t)<=sum(rk[b] for b in B if b<t) for t in range(n)):
            w=window(B,A,'coker')
            if w and connected(A,B): cands.append(('coker',A,B,rB-rA,w))
        # ker shape: B -> C (C=A here), b>c, C without O(1)
        C=A
        if C and 0 not in C and cB-cA==n-1 and rB>rA and all(sum(rk[c] for c in C if c>=t)<=sum(rk[b] for b in B if b>t) for t in range(n)):
            w=window(B,C,'ker')
            if w and connected(B,C): cands.append(('ker',C,B,rB-rA,w))
print(f"P^{n}, up to {maxsz} summands per side: {len(cands)} numerical candidates")
def build_map(src,tgt):
    # list of blocks: for each (i in src, j in tgt) with src_k > tgt_k a random xi
    blocks={}
    for i,a in enumerate(src):
        for j,b in enumerate(tgt):
            if a>b: blocks[(i,j)]=(a-b,rand_xi(a-b))
    return blocks
def fiber_map(src,tgt,blocks,v):
    # matrix of src_x -> tgt_x in bases of Lambda^k(v^perp)
    FB_s=[fiber_basis(a,v) for a in src]; FB_t=[fiber_basis(b,v) for b in tgt]
    rows=sum(F.shape[1] for F in FB_t); cols=sum(F.shape[1] for F in FB_s)
    big=np.zeros((sum(len(subsets[b]) for b in tgt),cols),dtype=np.int64)
    ro=[0];[ro.append(ro[-1]+len(subsets[b])) for b in tgt]
    co=[0];[co.append(co[-1]+F.shape[1]) for F in FB_s]
    for (i,j),(d,xi) in blocks.items():
        Mc=contract_matrix(d,xi,src[i])
        big[ro[j]:ro[j+1],co[i]:co[i+1]]=(Mc@FB_s[i])%P
    return big, sum(rk[b] for b in tgt), cols
def global_map(src,tgt,blocks):
    # H^0(Omega^a(a+1)) = Lambda^{a+1} W*, contraction by same xi
    ro=[0];[ro.append(ro[-1]+len(subsets[b+1])) for b in tgt]
    co=[0];[co.append(co[-1]+len(subsets[a+1])) for a in src]
    G=np.zeros((ro[-1],co[-1]),dtype=np.int64)
    for (i,j),(d,xi) in blocks.items():
        G[ro[j]:ro[j+1],co[i]:co[i+1]]=contract_matrix(d,xi,src[i]+1)
    return G
random.seed(1)
def h0omega(k,t):
    # h^0(Omega^k(t)) on P^n by Bott (k>=0)
    if k==0: return comb(n+t,n) if t>=0 else 0
    if t<=k: return 0
    return comb(t+n-k,t)*comb(t-1,k)
def rigorous_exclusion(kind,X,Y,r):
    # X = A (coker) or C (ker); Y = B.  Returns reason string or ''.
    w=window(Y,X,kind)
    for (i,s_) in w:
        if not (-(n-1)<=s_<=-2): return 'window violation (Thm A1)'
        if n>=4 and (i,s_) in [(1,-(n-1)),(n-2,-2)]: return 'corner violation (Thm B)'
    if kind=='coker':
        h0=sum(comb(n+1,b+1) for b in Y)-sum(comb(n+1,a+1) for a in X)
    else:
        for t in range(-1,n+2):
            if sum(h0omega(b,b+1+t) for b in Y)<sum(h0omega(c,c+1+t) for c in X): return f'H^1(E({t}))!=0 forced (Griffiths)'
        h0=sum(comb(n+1,b+1) for b in Y)-sum(comb(n+1,c+1) for c in X)
    if h0<r+1: return f'h0(E)={h0}<rank+1 (normalized g.g. needs h0>rank)'
    if r==1: return 'rank 1 but window nonzero'
    # forced isomorphism of non-isomorphic homogeneous bundles (Krull-Schmidt):
    for t in range(n):
        if kind=='ker':
            tg=[c for c in X if c>=t]; sr=[b for b in Y if b>t]
            if tg and sum(rk[c] for c in tg)==sum(rk[b] for b in sr): return 'forced iso B_{>t}=C_{>=t}'
        else:
            sr=[a for a in X if a<=t]; tg=[b for b in Y if b<t]
            if sr and sum(rk[a] for a in sr)==sum(rk[b] for b in tg): return 'forced iso A_{<=t}=B_{<t}'
    return ''
VERB=len(sys.argv)>4
summary={}
for kind,X,Y,r,w in cands:
    ok_all=True; note=rigorous_exclusion(kind,X,Y,r)
    if note:
        summary['RIGOROUS: '+note.split('(')[0].split('=')[0]]=summary.get('RIGOROUS: '+note.split('(')[0].split('=')[0],0)+1; continue
    note=''
    pts=[]
    for t in range(trials+8):
        pts.append(None)
    blocks_fixed=build_map(X,Y) if kind=='coker' else build_map(Y,X)
    special=[np.array([xi.get((q,),0) for q in range(N)],dtype=np.int64) for (d,xi) in blocks_fixed.values() if d==1]
    plist=[np.array([random.randrange(P) for _ in range(N)],dtype=np.int64) for _ in range(trials)]+special
    for t,v in enumerate(plist):
        if kind=='coker':
            blocks=blocks_fixed
            Mx,_,cols=fiber_map(X,Y,blocks,v)
            if rank_mod(Mx)<cols: ok_all=False; note='A_x->B_x not injective at '+('special point' if t>=trials else 'random point'); break
        else:
            blocks=blocks_fixed
            Mx,trk,cols=fiber_map(Y,X,blocks,v)
            if rank_mod(Mx)<trk: ok_all=False; note='B_x->C_x not surjective at '+('special point' if t>=trials else 'random point'); break
            # global generation at x
            G=global_map(Y,X,blocks); K=nullspace(G%P,G.shape[1])
            # evaluation H^0(B)=sum Lambda^{b+1}W* -> B_x : contraction by v, landing in Lambda^b W*
            ev=np.zeros((sum(len(subsets[b]) for b in Y),G.shape[1]),dtype=np.int64)
            ro=[0];[ro.append(ro[-1]+len(subsets[b])) for b in Y]; co=[0];[co.append(co[-1]+len(subsets[b+1])) for b in Y]
            for i,b in enumerate(Y):
                ev[ro[i]:ro[i+1],co[i]:co[i+1]]=contract_matrix(1,{(q,):int(v[q]) for q in range(N) if v[q]},b+1)
            img=(ev@K)%P
            if rank_mod(img)<r: ok_all=False; note=('not g.g. at special point' if t>=trials else 'not g.g. at random point'); break
    summary['heuristic: '+note if note else 'SURVIVES']=summary.get('heuristic: '+note if note else 'SURVIVES',0)+1
    if ok_all or VERB: print(f"{kind:5s} src/tgt={X if kind=='coker' else Y}->{Y if kind=='coker' else X} rank {r} window {sorted(w)[:3]}{'...' if len(w)>3 else ''}: {'SURVIVES random tests' if ok_all else note}")

print('summary:',{k.split(' (')[0]:v for k,v in summary.items()})
