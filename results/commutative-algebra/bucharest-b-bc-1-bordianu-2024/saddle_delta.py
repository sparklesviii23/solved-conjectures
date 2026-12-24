exec(open('saddle_scan.py').read().split('for mode in')[0])
import numpy as np
from scipy.optimize import brentq, minimize_scalar
def loc(c,mode,lo,hi):
    r=minimize_scalar(lambda k:-gap(c,k,mode),bounds=(lo,hi),method='bounded',options={'xatol':1e-13}); return -r.fun,r.x
g=lambda w: abs(w*w/(2*w-1))
for mode,lo,hi,a,b in (('ideal',0.15,0.35,0.77,0.80),('quot',0.14,0.25,0.432,0.444)):
    cs=brentq(lambda c:loc(c,mode,lo,hi)[0],a,b,xtol=1e-12); ks=loc(cs,mode,lo,hi)[1]
    e=1e-5; D=(loc(cs+e,mode,lo,hi)[0]-loc(cs-e,mode,lo,hi)[0])/(2*e)
    r=saddles(cs,ks); wc=[w for w in r if abs(w.imag)>1e-9][0]; wr=[w.real for w in r if abs(w.imag)<=1e-9 and w.real>1]
    lg=np.log(g(wc)) - (np.log(g(min(wr,key=lambda w:ReP(w,cs,ks)))) if mode=='quot' else 0)
    print(mode,'c*=%.8f kappa*=%.5f dgap/dc=%.5f w_c=%s log|g| diff=%.5f  delta=%.5f -> predicted equality density %.5f'%(cs,ks,D,np.round(wc,5),lg,lg/D,1-lg/D))
