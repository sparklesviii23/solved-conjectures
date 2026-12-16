# Positivity certificates for series of the form
#   X(q) * prod_{o in O_rest} (1+q^o) / prod_{t in T_rest} (1-q^t)
# where X(q) = P(q)/prod_{t in T}(1-q^t) is checked to have nonnegative coefficients for ALL n:
#   with L = lcm(T), 1/prod_T(1-q^t) = A(q)/(1-q^L)^d, so X = Y/(1-q^L)^d, Y = P*A polynomial;
#   coeff_n(X) = sum_{j<=n, j=n mod L} y_j * C((n-j)/L + d-1, d-1).
#   For n > deg Y this is a polynomial in m=floor(n/L) for each residue; we check it is >= 0 for all m
#   by exact evaluation up to a bound beyond which all its derivatives' signs are fixed (leading coeff > 0
#   and value nonneg and increasing), implemented by checking forward differences of order 0..d-1 >= 0
#   at the first m after deg Y (all higher differences are then constant >= 0 sequences).
from math import lcm, comb
from fractions import Fraction
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): c[i+j]+=x*y
    return c
def check(P,T,verbose=False):
    L=1
    for t in T: L=lcm(L,t)
    d=len(T); Y=P[:]
    for t in T:
        A=[0]*(L-t+1)
        for k in range(0,L,t): A[k]=1
        Y=polymul(Y,A)
    D=len(Y)-1
    # direct check for n <= D + d*L
    Nmax=D+(d+1)*L
    def coef(n):
        s=0; j=n%L
        while j<=n and j<=D:
            if Y[j]: s+=Y[j]*comb((n-j)//L+d-1,d-1)
            j+=L
        return s
    for n in range(Nmax+1):
        if coef(n)<0: return False,n
    # for n > D, per residue r the sequence g(m)=coef(r+mL) is a polynomial of degree <= d-1 in m;
    # check forward differences of all orders >= 0 at m0 where r+m0L > D (then nonneg for all m>=m0)
    for r in range(L):
        m0=(D-r)//L+1
        # interpolate g(m)=coef(r+mL), degree <= d-1, from d points m0..m0+d-1 (Newton form -> monomial)
        xs=[m0+i for i in range(d)]; ys=[Fraction(coef(r+x*L)) for x in xs]
        # solve Vandermonde
        n_=d; Mx=[[Fraction(x)**p for p in range(n_)]+[y] for x,y in zip(xs,ys)]
        for col in range(n_):
            piv=next(i for i in range(col,n_) if Mx[i][col]!=0); Mx[col],Mx[piv]=Mx[piv],Mx[col]
            Mx[col]=[v/Mx[col][col] for v in Mx[col]]
            for i in range(n_):
                if i!=col: Mx[i]=[a_-Mx[i][col]*b_ for a_,b_ in zip(Mx[i],Mx[col])]
        cf=[Mx[p][n_] for p in range(n_)]
        while len(cf)>1 and cf[-1]==0: cf.pop()
        # sanity: one extra point must agree
        xe=m0+d; ge=sum(c*xe**p for p,c in enumerate(cf))
        if ge!=coef(r+xe*L): return False,('interp',r)
        if cf[-1]<0: return False,('lead',r)
        if len(cf)==1:
            if cf[0]<0: return False,('const',r)
            continue
        Rb=1+max(abs(c/cf[-1]) for c in cf[:-1])
        for m in range(m0,int(Rb)+2):
            if sum(c*m**p for p,c in enumerate(cf))<0: return False,('poly',r,m)
    return True,None
def poly_from_factors(minus=[],plus=[]):
    P=[1]
    for e in minus:
        f=[0]*(e+1); f[0]=1; f[e]=-1; P=polymul(P,f)
    for e in plus:
        f=[0]*(e+1); f[0]=1; f[e]+=1; P=polymul(P,f)
    return P
if __name__=='__main__':
    odd=[1]+list(range(9,200,2))
    for nodd in range(1,40):
        S=odd[:nodd]
        for T in ([18],[18,30],[18,30,42]):
            P=poly_from_factors(minus=[10,14],plus=S)
            ok,w=check(P,T)
            if ok: print('F certificate: S =',S,'T =',T); raise SystemExit
    print('no certificate found')
