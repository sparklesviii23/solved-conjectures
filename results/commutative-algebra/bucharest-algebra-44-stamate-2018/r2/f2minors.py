# explore 4x4 minors of phi2 for F2 (symbolic exponents)
import itertools, sympy as sp
a,b,c,e,f = sp.symbols('a b c e f', positive=True, integer=True)
x1,x2,x3,x4 = sp.symbols('x1:5')
g = [x1**(a+1)-x2**b*x3, x1**a*x2**(c+1)-x3*x4, x1**a*x2*x3**e-x4**(f+1), x1*x4-x2**(b+c+1), x2**c*x4**f-x3**(e+1)]
S = sp.Matrix([[-x4,-x2**(c+1),-x2*x3**e,0,0,-g[4]],
               [x2**b,x1,0,x3**e,x4**f,0],
               [0,0,x1,-x2**c,-x3,0],
               [x1**a,x3,x4**f,0,0,0],
               [0,0,x2**(b+1),-x4,-x1**a*x2,g[0]]])
for R in itertools.combinations(range(5),4):
  for C in itertools.combinations(range(6),4):
    d = sp.factor(sp.expand(S.extract(list(R),list(C)).det()))
    if d!=0 and len(str(d))<60: print(R,C,d)
