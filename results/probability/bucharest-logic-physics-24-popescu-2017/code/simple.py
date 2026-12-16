# Exact rational I and E for f = (1/2pi)(1 + a cos x + c cos 2x + d sin 2x), via Fourier convolution.
from fractions import Fraction as F
import math, itertools
def IE(a,c,d):
    # complex Fourier coeffs g_k of g = 2pi f: g_0=1, g_{+-1}=a/2, g_{+-2}=(c -+ i d)/2 ; H = conj fn: H_k = -i sgn(k) g_k
    g={0:(F(1),F(0)),1:(a/2,F(0)),-1:(a/2,F(0)),2:(c/2,-d/2),-2:(c/2,d/2)}
    mul=lambda p,q:(p[0]*q[0]-p[1]*q[1],p[0]*q[1]+p[1]*q[0])
    H={k:mul((F(0),F(-1 if k>0 else 1)),v) for k,v in g.items() if k!=0}
    # I = (1/2pi)\int H^2 g dx = sum_{k1+k2+k3=0} H_k1 H_k2 g_k3
    I=(F(0),F(0))
    for k1,v1 in H.items():
        for k2,v2 in H.items():
            k3=-(k1+k2)
            if k3 in g:
                t=mul(mul(v1,v2),g[k3]); I=(I[0]+t[0],I[1]+t[1])
    assert I[1]==0
    E=a*a/4+(c*c+d*d)/8
    return I[0],E
def minval(a,c,d,M=20000):
    return min(1+a*math.cos(x)+c*math.cos(2*x)+d*math.sin(2*x) for x in (2*math.pi*j/M for j in range(M)))
best=None
for a in [F(i,20) for i in range(1,21)]:
    for c in [F(i,20) for i in range(-12,13)]:
        for d in [F(i,20) for i in range(0,13)]:
            m=minval(float(a),float(c),float(d),2000)
            if m<0.05: continue
            I,E=IE(a,c,d); r=I/E
            if best is None or r<best[0]: best=(r,a,c,d,m)
r,a,c,d,m=best
I,E=IE(a,c,d)
lip=float(abs(a)+2*abs(c)+2*abs(d)); M=200000
cert=minval(float(a),float(c),float(d),M)-lip*math.pi/M
print(f"f=(1/2pi)(1 + {a} cos x + {c} cos 2x + {d} sin 2x)")
print(f"E = {E} = {float(E):.10f}\nI = {I} = {float(I):.10f}\nI/E = {I/E} = {float(I/E):.10f} < 2: {I/E<2}")
print(f"min of 2pi f >= {cert:.6f} (grid {M} + Lipschitz {lip:.3f})")
# sanity: 1 + a cos x family gives I/E = 2 exactly
print("sanity 1+(7/10)cos x:", IE(F(7,10),F(0),F(0)))
