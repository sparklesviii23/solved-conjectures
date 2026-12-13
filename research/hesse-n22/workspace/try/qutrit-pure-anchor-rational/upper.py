from pathlib import Path
import sys,json
from math import isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nets import A,V,F
from roots import score
assert __debug__
Z=[F(c,10**10) for c in json.loads((Path(__file__).resolve().parent.parent/'qutrit-pure-symmetric-cone'/'coeff.json').read_text())]
t=F(42459338,10**8)
a=(1-t)/2
g=(V+A)*t-A*a
k=(V+A)*a-A*t
x0=g*(g+a-t)/(a*t)
assert 0<x0<1
w=F(isqrt(int(10**36*x0/(1-x0)))-1,10**18)
x=w*w/(1+w*w)
assert 0<x<F(637415,10**6)
assert min(g,k)>0
assert min(g*(g+a-t),k*(k+t-a))>a*t*x
q=score(x,F(1),t,a,F(0),Z,w/(1+w*w))
print('slope',w,'t',t,'x',x)
print('threshold bracket, units 1e-14',int(q*10**14),int(q*10**14)+1)
assert F('.00357936792488')<q<F('.00357936792490')
