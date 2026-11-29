"""Exact rational sanity fixture for the proof (not its verification)."""
import sympy as S
x = S.symbols("x")
F1 = 2*x/(x+1)
F2 = 12*x/(x+3)
F = F1+F2
assert [(S.diff(t,x).subs(x,0),S.limit(t,x,S.oo)) for t in [F1,F2]] == [(2,2),(4,12)]
g = S.limit(F,x,S.oo)
child = S.cancel(g*F/(g-F))
assert S.limit(child/x,x,S.oo) == S.Rational(98,19)
assert S.diff(F,x).subs(x,0)==6
print("Exact star admittance and rejection of the fused branch both pass.")
Fstar=x/(x+1)+x/(x+S.Rational(1,3))
Y=3*x+x/(2*x+1)
assert S.cancel(Fstar-2*Y/(2+Y))==0
assert S.denom(S.cancel(Fstar)).as_poly(x).degree()==2
shared=8*x/(x+2)
assert S.denom(S.cancel(Fstar+shared)).as_poly(x).degree()==3
print("Exact three- and four-node full-visible-mode aliases pass.")
