"""Numerical inequalities used in stability.md. All literals are exact."""
from fractions import Fraction as F
if not __debug__: raise RuntimeError('Assertions required')
M=F('.445')
E0=F(9,4)-1/M
assert 0<E0<F('.00281')
H=F('.518')
b=3-5*H
assert M<1/(9*H*(1-H)) and M<3/(3-b)**2 and 6*H*H<1/M
assert E0*(1+3*H/b)<F('.0135')
def estimate(E,b,H,u,p,r,eta,D):
    E,b,H,u,p,r,eta,D=map(F,(E,b,H,u,p,r,eta,D))
    assert 2*E<u*u
    assert 0<p<(b-u/2)/(2*H) and p<F('0.5')
    assert 0<r<1 and r*r*b*b*p>2*E*(1-p)
    assert r>2*E/(b*b)
    assert M*E<eta*b*b*(1-r) and eta*r<D
estimate('.0135',b,H,'.1644','.316','.591','.088','.053')
assert (8*M+2*F('.053'))*H*H<1 and M-F('.088')>F('.053')
q=F('.00282')
H=F('.5')+q
b=F('.5')-3*q
assert b>F('.4915') and H<F('.503')
estimate('.00282','.485','.503','.0751','.444','.174','.0065','.0012')
estimate('.00564','.485','.503','.1063','.429','.253','.0144','.0037')
lo,hi=F('1.5')-q,F('1.5')+q
D0,D1=F('.0012'),F('.0037')
E=M*E0+H**3*(D0+D1)
assert E<F('.00188')
l0=H**3*D1/(F('.49')*F('.24'))
ell=F('.00097')
assert lo/3>F('.49') and (lo-1)/2>F('.24')
assert H**3*D1<ell*(1-l0)*(lo-1-l0) and ell/b<F('.002')
L=hi*(1-M*(3-b))+M*lo**2/3
U=lo*(1-M*(3-H))+M*(hi**2/3+3*(H-b)**2/4)+2*E/b
assert 1-M*(3-H)<0
assert L>F('.1577') and U<F('.1762')
cl,ch=F('.307'),F('.356')
assert (F('.1577')-ell-F('.002'))/(hi-1+ell)>cl
assert F('.1762')/(lo-1-ell)<ch
assert b*b*cl*(1-cl-F('.002'))>F('.226')**2
assert H*H*ch*(1-ch)<F('.241')**2
l,u=F('.226'),F('.241')
assert l*l/(2*u*u)-1>F('-.561') and u*u/(2*l*l)-1<F('-.431')
assert 1-F('.561')**2>F('.827')**2 and 1-F('.431')**2<F('.903')**2
assert F('.866')**2<F(3,4)<F('.867')**2
assert F('.069')**2+F('.040')**2<F('.0064')
assert cl>F('.554')**2 and F(1,3)>F('.577')**2
assert ch<F('.597')**2 and F(1,3)<F('.578')**2
assert 1-ch-F('.002')>F('.801')**2 and F(2,3)>F('.816')**2
assert 1-cl<F('.833')**2 and F(2,3)<F('.817')**2
assert F('.024')**2+F('.017')**2+F('.0064')+F('.002')<F('.0093')
print("All stability estimates hold at D = 89/200.")
