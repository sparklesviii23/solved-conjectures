"""Exact finite test of the brace identity on generators of  <diag, Q1, Q2>  inside P = H ⊓ H
(product in 2Halg of the Hopf brace H with itself), H finite-dimensional.

P = A°,  A = H* * H*  (free product, letters (c,k) = e^k in copy c).
Generator families of elements of P:
   d : Phi_d(h)(a) = pi_d(a)(h)   pi_d = fold map A -> H*          (image of (id,id): H -> P)
   1 : Phi_1(h)(a) = pi_1(a)(h)   pi_1 = id on copy 1, augmentation on copy 2  (image of (id,eps1))
   2 : symmetric.
For types (s,t,r) the brace defect  u∘(v·w) - (u1∘v)S(u2)(u3∘w),  u=Phi_s(h), v=Phi_t(y), w=Phi_r(z)
evaluated at a in A equals  < Fmap(a) - contract(Gmap(a)), h⊗y⊗z >  where
   Fmap : A -> H*^{⊗3}                      algebra map  (pi_s⊗pi_t⊗pi_r)(id⊗Δ•)Δ∘
   Gmap : A -> H*⊗H*⊗(H*)^op⊗H*⊗H*          algebra map  a -> pi_s(a1')⊗pi_t(a1'')⊗pi_s(S a2)⊗pi_s(a3')⊗pi_r(a3'')
   contract(L1⊗L2⊗L3⊗L4⊗L5) = (L1*L3*L4) ⊗ L2 ⊗ L5 .
Both are algebra maps, so the image of A is the Krylov span of the left-multiplication operators of
the letters applied to the unit; we BFS over words and report the first word with nonzero defect.
All arithmetic is exact (Python ints in object arrays for the certificate re-check).
"""
import numpy as np, itertools, sys
from check_product import sweedler4, opposite, Brace, group_alg

def dual_data(B):
    n = B.n; H = B.dot; C = B.circ
    Mul = np.zeros((n,n,n), dtype=np.int64)          # e^i * e^j = sum_k Mul[i,j,k] e^k  (convolution)
    for k in range(n):
        for (i,j),c in H.comult[k].items(): Mul[i,j,k] += int(c)
    Dd = np.zeros((n,n,n), dtype=np.int64)           # Δ•*(e^k) = sum Dd[k,i,j] e^i⊗e^j
    Dc = np.zeros((n,n,n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            for k,c in H.mult[i][j].items(): Dd[k,i,j] += int(c)
            for k,c in C.mult[i][j].items(): Dc[k,i,j] += int(c)
    Sd = np.zeros((n,n), dtype=np.int64)             # S•*(e^k) = sum_j Sd[k,j] e^j
    for j in range(n):
        for k,c in H.anti[j].items(): Sd[k,j] += int(c)
    unitstar = np.array([int(H.counit[m]) for m in range(n)], dtype=np.int64)   # eps
    one_eval = np.array([int(H.unit[m]) for m in range(n)], dtype=np.int64)     # e^k(1)
    return dict(n=n, Mul=Mul, Dd=Dd, Dc=Dc, Sd=Sd, eps=unitstar, ev1=one_eval)

def pi_letter(D, typ, c, k):
    """pi_typ of letter e^k in copy c, as vector in H*."""
    n=D['n']; v=np.zeros(n,dtype=np.int64)
    if typ=='d' or (typ=='1' and c==1) or (typ=='2' and c==2):
        v[k]=1
    else:
        v = D['ev1'][k]*D['eps']
    return v

def letter_images(D, s,t,r, c,k):
    n=D['n']; Dd,Dc,Sd=D['Dd'],D['Dc'],D['Sd']
    # F: sum Dc[k,i,j] Dd[j,p,q] pi_s(i)⊗pi_t(p)⊗pi_r(q)
    P = {typ: np.stack([pi_letter(D,typ,c,m) for m in range(n)]) for typ in 'd12'}  # P[typ][m] vector
    F = np.einsum('ij,jpq,ia,pb,qc->abc', Dc[k], Dd, P[s], P[t], P[r])
    # G: Δ•^(2) e^k = sum Dd[k,i,j] Dd[j,p,q] e^i⊗e^p⊗e^q ; Δ∘ on i, S on p, Δ∘ on q
    SP = Sd @ P[s]          # row p : pi_s(S* e^p) = sum_j Sd[p,j] pi_s(e^j)
    G = np.einsum('ij,jpq,iab,qmn,ax,by,pz,mu,nw->xyzuw', Dd[k], Dd, Dc, Dc, P[s], P[t], SP, P[s], P[r])
    return F, G

def mul_tensor(X, Y, M, ops):
    """product in tensor product algebra; ops[l] True => opposite multiplication in leg l."""
    # generic: contract leg by leg
    d = X.ndim
    idx = 'abcdefgh'[:d]; jdx='ijklmnop'[:d]; kdx='qrstuvwx'[:d]
    terms=[X, Y]; subs=[idx, jdx]
    for l in range(d):
        terms.append(M.transpose(1,0,2) if ops[l] else M)
        subs.append(idx[l]+jdx[l]+kdx[l])
    expr=','.join(subs)+'->'+kdx
    return np.einsum(expr, *terms, optimize=True)

def run(B, types, maxwords=4000, verbose=True):
    D = dual_data(B); n=D['n']; Mul=D['Mul']
    s,t,r = types
    letters=[(c,k) for c in (1,2) for k in range(n)]
    imgs={L: letter_images(D,s,t,r,*L) for L in letters}
    unitF = np.einsum('a,b,c->abc', D['eps'],D['eps'],D['eps'])
    unitG = np.einsum('a,b,c,d,e->abcde', *([D['eps']]*5))
    def contract(G):
        # (L1*L3*L4)⊗L2⊗L5
        T = np.einsum('ayzuw,azq->qyuw', G, Mul)       # L1*L3 -> q   (G legs x=a,y,z,u,w)
        T = np.einsum('qyuw,qup->pyw', T, Mul)          # (L1L3)*L4 -> p
        return T
    def defect(F,G): return F - contract(G)
    # BFS with exact rank test mod a large prime on concatenated vector
    p = 2_147_483_629
    basis=[]; pivots=[]
    def reduce(vec):
        v = vec % p
        for (piv, b) in zip(pivots, basis):
            if v[piv]: v = (v - v[piv]*b) % p
        return v
    def add(vec):
        v = reduce(vec)
        nz = np.nonzero(v)[0]
        if len(nz)==0: return False
        piv=nz[0]; inv=pow(int(v[piv]),p-2,p); v=(v*inv)%p
        # keep reduced
        for i,b in enumerate(basis):
            if b[piv]: basis[i]=(b-b[piv]*v)%p
        basis.append(v); pivots.append(piv); return True
    queue=[((), unitF, unitG)]
    add(np.concatenate([unitF.ravel(), unitG.ravel()]))
    qi=0; checked=0
    while qi < len(queue):
        w,Fw,Gw = queue[qi]; qi+=1
        dv = defect(Fw,Gw)
        checked+=1
        if np.any(dv):
            return w, dv
        for L in letters:
            Fl,Gl = imgs[L]
            Fn = mul_tensor(Fl, Fw, Mul, [False]*3)
            Gn = mul_tensor(Gl, Gw, Mul, [False,False,True,False,False])
            if add(np.concatenate([Fn.ravel(), Gn.ravel()]).astype(object).astype(np.int64)):
                queue.append(((L,)+w, Fn, Gn))
        if len(queue)>maxwords: break
    if verbose: print(f'  types {types}: image dim {len(basis)}, checked {checked}, no defect')
    return None, None

if __name__=='__main__':
    H4=sweedler4(); H4op=opposite(H4)
    which = sys.argv[1] if len(sys.argv)>1 else 'opH4'
    B = {'opH4':Brace(H4,H4op), 'trivH4':Brace(H4,H4)}[which]
    for types in itertools.product('d12', repeat=3):
        w,dv = run(B, types)
        if w is not None:
            print('DEFECT types',types,'word',w)
            nzi = np.argwhere(dv)
            for ix in nzi[:6]: print('   coeff at (h,y,z) dual-basis index',tuple(ix),'=',dv[tuple(ix)])
