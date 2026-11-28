from pathlib import Path
import runpy
import sympy as s
base=runpy.run_path(str(Path(__file__).with_name('replay.py')))
a,b,c,d,e,f,g,h,i=(base[x] for x in 'abcdefghi')
k,l,p,U,V,W,X,Y,Z=s.symbols('k1 k2 k3 d1 d2 d3 e1 e2 e3')
sub=dict(zip((a,b,c,d,e,f,g,h,i),(k,k+X-U,k-U,l,l+Y-V,l-V,p,p+Z-W,p-W)))
F=U*V*p-(U*l+Y*k)*W
G=U*V*Z-X*Y*W
H=(U*l+Y*k)*Z-X*Y*p
J=V*(k*Z-X*p)+W*X*l
assert all(s.expand(eq.subs(sub)-r)==0 for eq,r in zip(base['J'],(F+H,J-G,-F,H-G,J)))
assert s.expand(J.subs({W:U*V,Z:X*Y,p:U*l+Y*k}))==0
def check(arrows,n):
  for x in range(n):
    for y in range(n):
      a,b,c=arrows(x),arrows(y),arrows((x+y)%n)
      pp=(a[0]*b[0],a[1]*b[1],a[0]*b[2]+b[1]*a[2])
      assert s.Matrix(pp).cross(s.Matrix(c))==s.zeros(3,1)
      assert b[0]*(a[2]*c[1]-a[1]*c[2])+c[0]*a[1]*b[2]==0
for size in range(1,29):
  for period in range(1,size+1):
    if not size%period: check(lambda x:(0,0,1) if x%period else (1,1,0),size)
print('Division-free residual chart and exact mixed-chart tests passed.')
