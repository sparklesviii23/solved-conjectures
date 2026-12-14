"""Exact interval checks in the exposed tetrahedron face calculation."""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-flagged-jung'))
from constants import Q,Interval as J
s=1/J(3).sqrt();d=(J(2)/3).sqrt()
k=3+s;L=2*k-Q(4,3)
q=(L-(L*L-Q(4,3)*k*k).sqrt())/(2*k*k)
p=(1-2*q).sqrt();V=1-3*q
assert q.lo>0 and (1-k*q).lo>0 and p.lo>0
c2=(1+s)/2;e2=(1-s)/2
g=e2+d/(2*p)
T=2*(1-2*q)+2*q*g
rho=2*J(2).sqrt()/3
low=1-T
high=T-1-rho-g
def bounds(x,l,h,label):
    assert Q(l)<x.lo<=x.hi<Q(h)
    print(label,l,'to',h)
bounds(V,'.79845220447136','.79845220447137','visibility')
bounds(g,'.64','.66','flag parameter')
bounds(T,'1.81','1.83','pair score before shifts')
bounds(low,'-.83','-.81','left endpoint')
bounds(high,'-.79','-.76','right endpoint')
assert (c2-p*p*e2-2*q*g).lo>0
assert (1+s+d*p-2*g).lo>0
assert (T-1-g).lo>0
assert (1+rho-T).lo>0
assert (T+2*low).lo>0
assert (1+low).lo>0 and (high+g).hi<0
assert (high+Q(1,2)).hi<0
assert (low+1).lo>Q(17,100) and (-high-g).lo>Q(1,10)
assert (-high).lo>Q(76,100)
assert ((1+low)*(-high)*(-high-g)).lo>Q(1,80)
assert (V*g+high+q*(1+g)).hi<0 and (high+q*(1+g)).hi<0
assert (T/2+low).lo>0 and (1+low).lo>0 and (4-2*g).lo>0
print('nonzero stationary factor and strict endpoint constraints PASS')
print('unit signal scale, all ordinary vs flag determinants > 1/80 PASS')
print('full PSD flag rank and strict unnoised and noisy slacks PASS')
