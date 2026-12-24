"""Test whether the image of the canonical map  H1 ∐ H2 -> H1 ⊓ H2  (both taken in 2Halg)
satisfies the Hopf-brace identity, for finite-dimensional Hopf braces H1, H2.

Model: for finite-dim H_i, the Coalg / 2Halg product is P = A°, A = H1* * H2* (free product
of algebras), with Delta_bullet, Delta_circ, S_bullet on A extended (anti)multiplicatively from
the duals of the two multiplications/antipodes of H_i.  Elements of P are functionals on A; we
evaluate them on words of the free algebra F on the letters e^k (a lift of A: the kernel F->A is
a bi-ideal stable under S, and every functional used factors through A).

u = Phi_1(h):  u(word) = pi_1(word)(h), pi_1 : A -> H1* the algebra map that is the identity on
H1* and the augmentation beta -> beta(1) on H2*.  (Phi_1 = (id, eps 1) : H1 -> P.)

Brace defect:  D(u,v,w) = u∘(v·w) - (u1∘v) S(u2) (u3∘w)  evaluated at a in A:
  f(a) = u(a') v(a''_(1)) w(a''_(2))
  g(a) = u(a_(1)' S(a_(2)) a_(3)') v(a_(1)'') w(a_(3)'')
(Sweedler (i) for Delta_bullet, ' '' for Delta_circ.)
"""
from fractions import Fraction as Fr
from itertools import product
import sys

# ---------- Hopf algebra data -------------------------------------------------------------
class Hopf:
    def __init__(s, n, mult, comult, unit, counit, anti):
        s.n, s.mult, s.comult, s.unit, s.counit, s.anti = n, mult, comult, unit, counit, anti
        # mult[i][j] : dict k->c ; comult[k] : dict (i,j)->c ; unit : list ; counit : list
        # anti[j] : dict k->c   (S(b_j) = sum_k c b_k)

def vec_add(d, k, c):
    if c:
        d[k] = d.get(k, 0) + c
        if d[k] == 0: del d[k]

def sweedler4():
    # basis 0:1, 1:g, 2:x, 3:gx ; g^2=1, x^2=0, xg=-gx
    # represent monomials g^a x^b ; multiply g^a x^b * g^c x^d = (-1)^{b c} g^{a+c} x^{b+d}
    idx = {(0,0):0,(1,0):1,(0,1):2,(1,1):3}
    inv = {v:k for k,v in idx.items()}
    n = 4
    mult = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            a,b = inv[i]; c,d = inv[j]
            if b+d > 1: continue
            sign = -1 if (b*c)%2 else 1
            mult[i][j] = {idx[((a+c)%2, b+d)]: Fr(sign)}
    # Delta g = g⊗g ; Delta x = x⊗1 + g⊗x ; Delta(gx) = gx⊗g + 1⊗gx
    comult = [ {(0,0):Fr(1)}, {(1,1):Fr(1)}, {(2,0):Fr(1),(1,2):Fr(1)}, {(3,1):Fr(1),(0,3):Fr(1)} ]
    unit = [Fr(1),0,0,0]; counit = [Fr(1),Fr(1),0,0]
    # S(1)=1, S(g)=g, S(x)=-gx, S(gx)= S(x)S(g) = -gx g = x  (gxg = -x g g? compute: gx g = -g g x = -x) so -gxg = x
    anti = [ {0:Fr(1)}, {1:Fr(1)}, {3:Fr(-1)}, {2:Fr(1)} ]
    return Hopf(n, mult, comult, unit, counit, anti)

def group_alg(nn, op=lambda a,b,n:(a+b)%n, inv=lambda a,n:(-a)%n):
    mult = [[{op(i,j,nn):Fr(1)} for j in range(nn)] for i in range(nn)]
    comult = [{(k,k):Fr(1)} for k in range(nn)]
    unit = [Fr(1)]+[0]*(nn-1); counit=[Fr(1)]*nn
    anti = [{inv(k,nn):Fr(1)} for k in range(nn)]
    return Hopf(nn, mult, comult, unit, counit, anti)

def opposite(H):
    n = H.n
    mult = [[dict(H.mult[j][i]) for j in range(n)] for i in range(n)]
    # antipode of H^op is S^{-1}: invert matrix
    M = [[H.anti[j].get(k,0) for j in range(n)] for k in range(n)]  # M[k][j] = coeff of b_k in S(b_j)
    Minv = matinv(M)
    anti = [ {k: Minv[k][j] for k in range(n) if Minv[k][j]} for j in range(n)]
    return Hopf(n, mult, H.comult, H.unit, H.counit, anti)

def matinv(M):
    n=len(M); A=[[Fr(x) for x in row]+[Fr(int(i==j)) for j in range(n)] for i,row in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
        pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return [row[n:] for row in A]

class Brace:
    def __init__(s, dot, circ):  # two Hopf objects sharing comult/counit/unit
        s.dot, s.circ, s.n = dot, circ, dot.n

# ---------- check brace identity inside a single finite brace (sanity) ----------------------
def hmul(H, a, b):
    out={}
    for i,ca in a.items():
        for j,cb in b.items():
            for k,c in H.mult[i][j].items(): vec_add(out,k,ca*cb*c)
    return out
def hS(H,a):
    out={}
    for j,c in a.items():
        for k,d in H.anti[j].items(): vec_add(out,k,c*d)
    return out
def hDelta(H,a):
    out={}
    for k,c in a.items():
        for (i,j),d in H.comult[k].items(): vec_add(out,(i,j),c*d)
    return out
def brace_ok(B):
    n=B.n; e=lambda i:{i:Fr(1)}
    for x,y,z in product(range(n),repeat=3):
        lhs = hmul(B.circ, e(x), hmul(B.dot, e(y), e(z)))
        rhs={}
        for (i,j),c in hDelta(B.dot,e(x)).items():
            for (k,l),d in hDelta(B.dot,e(j)).items():
                t = hmul(B.dot, hmul(B.dot, hmul(B.circ,e(i),e(y)), hS(B.dot,e(k))), hmul(B.circ,e(l),e(z)))
                for m,v in t.items(): vec_add(rhs,m,c*d*v)
        if lhs!=rhs: return False
    return True

# ---------- free algebra F on letters (f,k) ----------------------------------------------
BR = {}  # factor -> Brace

def letter_coprod(L, which):
    f,k = L; H = BR[f].dot if which=='dot' else BR[f].circ
    out={}
    for i in range(H.n):
        for j in range(H.n):
            c = H.mult[i][j].get(k,0)
            if c: out[((L[0],i),),((L[0],j),)] = out.get((((L[0],i),),((L[0],j),)),0)+c
    return out

def tmul(X,Y):  # product in F⊗F
    out={}
    for (a1,a2),c in X.items():
        for (b1,b2),d in Y.items(): vec_add(out,(a1+b1,a2+b2),c*d)
    return out

_cop_cache={}
def coprod(word, which):
    key=(word,which)
    if key in _cop_cache: return _cop_cache[key]
    out={((),()):Fr(1)}
    for L in word: out=tmul(out, letter_coprod(L,which))
    _cop_cache[key]=out; return out

def letter_S(L):
    f,k=L; H=BR[f].dot
    return { ((f,j),): H.anti[j][k] for j in range(H.n) if H.anti[j].get(k,0)}

def antipode(word):  # S_bullet on F, anti-multiplicative
    out={():Fr(1)}
    for L in word:
        s=letter_S(L)
        new={}
        for w,c in out.items():
            for v,d in s.items(): vec_add(new, v+w, c*d)
        out=new
    return out

def fmul(X,Y):
    out={}
    for a,c in X.items():
        for b,d in Y.items(): vec_add(out,a+b,c*d)
    return out

# ---------- functionals ---------------------------------------------------------------------
def pi(f, word):
    """pi_f(word) as element of H_f* (dict k->coeff in dual basis)."""
    H = BR[f].dot
    cur = {k:H.counit[k] for k in range(H.n) if H.counit[k]}   # unit of H* = eps
    scal = Fr(1)
    for (g,k) in word:
        if g!=f:
            scal *= BR[g].dot.unit[k]
            if scal==0: return {}
        else:
            # convolution cur * e^k : (cur*e^k)(b_m) = sum cur(b_i) e^k(b_j) Delta(b_m)
            new={}
            for m in range(H.n):
                s=0
                for (i,j),c in H.comult[m].items():
                    if j==k: s+=c*cur.get(i,0)
                if s: new[m]=s
            cur=new
    return {k:v*scal for k,v in cur.items()}

class Func:
    def __init__(s, fn): s.fn=fn; s.cache={}
    def __call__(s, X):  # X dict word->c
        tot=0
        for w,c in X.items():
            if w not in s.cache: s.cache[w]=s.fn(w)
            tot+=c*s.cache[w]
        return tot

def Phi(f, h):  # h: dict basis->coeff in H_f
    return Func(lambda w: sum(c*h.get(k,0) for k,c in pi(f,w).items()))

def prod_func(u,v,which):
    def fn(w):
        return sum(c*u({a:Fr(1)})*v({b:Fr(1)}) for (a,b),c in coprod(w,which).items())
    return Func(fn)

def f_val(u,v,w,a):
    tot=0
    for (a1,a2),c in coprod(a,'circ').items():
        ua=u({a1:Fr(1)})
        if ua==0: continue
        for (b1,b2),d in coprod(a2,'dot').items():
            tot+=c*d*ua*v({b1:Fr(1)})*w({b2:Fr(1)})
    return tot

def g_val(u,v,w,a):
    tot=0
    for (a1,r),c in coprod(a,'dot').items():
        for (a2,a3),d in coprod(r,'dot').items():
            Sa2 = antipode(a2)
            for (p1,q1),e1 in coprod(a1,'circ').items():
                vq=v({q1:Fr(1)})
                if vq==0: continue
                for (p3,q3),e3 in coprod(a3,'circ').items():
                    wq=w({q3:Fr(1)})
                    if wq==0: continue
                    X = fmul(fmul({p1:Fr(1)},Sa2),{p3:Fr(1)})
                    tot+=c*d*e1*e3*vq*wq*u(X)
    return tot

def all_words(maxlen):
    letters=[(f,k) for f in BR for k in range(BR[f].n)]
    for L in range(1,maxlen+1):
        for w in product(letters,repeat=L): yield w

if __name__=='__main__':
    H4=sweedler4()
    H4op=opposite(H4)
    opbrace=Brace(H4,H4op); triv=Brace(H4,H4)
    C2=group_alg(2); trivC2=Brace(C2,C2)
    print('sanity: op-brace H4 is brace:',brace_ok(opbrace),' trivial H4:',brace_ok(triv))
    which=sys.argv[1] if len(sys.argv)>1 else 'opH4_trivH4'
    if which=='opH4_trivH4': BR[1]=opbrace; BR[2]=triv
    elif which=='opH4_trivC2': BR[1]=opbrace; BR[2]=trivC2
    elif which=='opH4_opH4': BR[1]=opbrace; BR[2]=opbrace
    elif which=='trivH4_trivH4': BR[1]=triv; BR[2]=triv
    maxlen=int(sys.argv[2]) if len(sys.argv)>2 else 3
    e=lambda i:{i:Fr(1)}
    gens=[(f,Phi(f,e(k)),k) for f in BR for k in range(BR[f].n)]
    found=0
    for (fu,u,ku),(fv,v,kv),(fw,w,kw) in product(gens,repeat=3):
        if fu==fv==fw: continue
        for a in all_words(maxlen):
            fv_=f_val(u,v,w,a); gv_=g_val(u,v,w,a)
            if fv_!=gv_:
                print(f'DEFECT u=Phi{fu}(b{ku}) v=Phi{fv}(b{kv}) w=Phi{fw}(b{kw}) a={a}: f={fv_} g={gv_}')
                found+=1
                if found>=5: sys.exit(0)
    print('no defect found with single-generator u,v,w and words up to length',maxlen)
