import numpy as np
from common import *
H=sic(); print([value(H,a) for a in (1,2,3,np.inf)], T3)
# exact reducible: doubled trine + tripled flag -> (16+18 sqrt2)/49
e=np.array([0,0,1.+0j]); tr=[np.array([np.cos(t),np.sin(t),0])+0j for t in (0,np.pi/3,2*np.pi/3)]
R=np.array([e,e,e]+[x for x in tr for _ in (0,1)]); print("doubled trine",[value(R,a) for a in (1,2,3,np.inf)],(16+18*2**.5)/49)
