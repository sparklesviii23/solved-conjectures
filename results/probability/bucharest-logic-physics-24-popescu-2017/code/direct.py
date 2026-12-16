# Direct (non-Fourier) check: E by double quadrature of -log|e^{ix}-e^{iy}|, Hmu by principal-value quadrature.
import math, sys
coef = [tuple(map(float, l.split()[1:])) for l in open("best_lsi.txt")]
s = float(sys.argv[1]) if len(sys.argv)>1 else 1.0
a=[c[0]*s for c in coef]; b=[c[1]*s for c in coef]; D=len(a)
f=lambda x:(1+sum(a[n]*math.cos((n+1)*x)+b[n]*math.sin((n+1)*x) for n in range(D)))/(2*math.pi)
N=1200; h=2*math.pi/N
xs=[(k+0.5)*h for k in range(N)]; fx=[f(x) for x in xs]
# E: grid offset y = x + h/2 grid to avoid the diagonal; log singularity integrable, error O(h log h)
ys=[k*h for k in range(N)]; fy=[f(y) for y in ys]
E=0.0
for i in range(N):
    xi=xs[i]; fi=fx[i]
    E+=fi*math.fsum(-math.log(abs(2*math.sin((xi-ys[j])/2)))*fy[j] for j in range(N))
E*=h*h
# H at grid points by p.v. (symmetric midpoint grid around x excludes y=x): H(x) = sum cot((x-y)/2) f(y) h, y on offset grid
I=0.0
for i in range(N):
    xi=xs[i]
    H=math.fsum(1/math.tan((xi-ys[j])/2)*fy[j] for j in range(N))*h
    I+=H*H*fx[i]*h
print(f"scale={s}: direct E={E:.6f}  direct I={I:.6f}  I/E={I/E:.6f}")
