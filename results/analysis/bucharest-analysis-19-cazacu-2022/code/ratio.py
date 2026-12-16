# Replay: python3 -I ratio.py
# 1D reduction of (1.11) for radial u = e^{-i phi} r^{-gamma} v(log r) supported where A = grad phi:
#   LHS = int (|v'-gamma v|^p - gamma^p |v|^p) dt,  RHS = int |v'|^p dt.
# Trapezoid v: ramp up on [0,L], plateau 1 on [L,L+P], ramp down on [L+P,2L+P].
# Integrals of piecewise-smooth functions by composite Simpson on fine grids.
def simpson(f,a,b,n):
    h=(b-a)/n; s=f(a)+f(b)
    for k in range(1,n): s+=(4 if k%2 else 2)*f(a+k*h)
    return s*h/3
def run(p,d,L,P=1.0,n=200000):
    g=(d-p)/p
    up=lambda t: abs(1/L-g*t/L)**p-(g*t/L)**p
    pl=lambda t: abs(-g)**p-g**p          # plateau: v=1, v'=0 -> 0
    dn=lambda t: abs(-1/L-g*(1-t/L))**p-(g*(1-t/L))**p
    lhs=simpson(up,0,L,n)+P*0+simpson(dn,0,L,n)
    rhs=2*L*(1/L)**p
    return lhs,rhs
for p,d in [(1.5,3),(1.2,3),(1.8,4),(1.5,2)]:
    print('p=%.2f d=%d'%(p,d))
    for L in [10,100,1000,10000]:
        l,r=run(p,d,L); print('   L=%6d  LHS=%.3e  RHS=%.3e  ratio=%.3e  ratio*L^(2-p)=%.3f'%(L,l,r,l/r,l/r*L**(2-p)))
