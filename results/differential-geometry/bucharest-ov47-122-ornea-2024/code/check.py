# Check that w -> alpha*w (alpha>0 real) and w -> w+a (a real) preserve
# the transversal form i dw^dwbar/(Im w)^2 used for the Inoue surface S^0.
import sympy as sp
x,y,al,a=sp.symbols('x y alpha a',real=True,positive=True)
w=x+sp.I*y
def density(f):
    # pullback of dw^dwbar/(Im w)^2 under holomorphic f is |f'|^2/(Im f)^2 times dw^dwbar
    W=sp.symbols('W')
    fp=sp.diff(f(W),W).subs(W,w)
    return sp.simplify(sp.Abs(fp)**2/sp.im(sp.expand(f(w)))**2*y**2)
print('scaling ratio', density(lambda W: al*W))
print('translation ratio', density(lambda W: W+a))
