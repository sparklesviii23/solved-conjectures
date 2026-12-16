# Sanity check of the series facts used in notes.md (coefficients up to degree D).
from math import comb
D=120
def C(n,k): return comb(n,k) if 0<=k<=n else 0
def ser_pow(e):  # (1-u)^e as series, e integer (may be negative)
    if e>=0: return [(-1)**k*C(e,k) for k in range(D+1)]
    return [C(-e-1+k,k) for k in range(D+1)]
def mul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(D+1)]
def G(n,e):   # ((1-u)^{-e} - (1-u)^{n-e})/u
    x=ser_pow(-e); y=ser_pow(n-e) + [0]
    x=x+[C(e+D,D+1)]
    return [x[j+1]-y[j+1] for j in range(D+1)]
ok=True
for m in range(0,25):
    if min(G(2*m+1,m))<0: ok=False; print("odd fail",m)
for a in range(1,25):
    F=mul(ser_pow(-1),G(2*a,a-1))
    if min(F)<0: ok=False; print("F fail",a)
    g=G(2*a,a-1)
    if g[0]!=2*a or g[1]!=-a or min(g[2:])<0: ok=False; print("G shape fail",a)
    for b in range(1,25):
        if min(mul(F,G(2*b,b-1)))<0: ok=False; print("pair fail",a,b)
print("all ok" if ok else "FAIL")
