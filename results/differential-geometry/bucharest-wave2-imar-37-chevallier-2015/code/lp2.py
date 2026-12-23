import numpy as np
from lp1 import lp
E=1e-300
shapes = {
 'cyl': lambda a: (lambda p: np.minimum(1/np.maximum(np.cos(p),E), a/np.maximum(np.sin(p),E))),
 'bicone': lambda a: (lambda p: 1/np.maximum(np.cos(p)+np.sin(p)/a, E)),      # apex z=1, base radius a
 'spindle_cyl': lambda a: (lambda p: np.minimum(1/np.maximum(np.cos(p)+0.5*np.sin(p)/a,E), a/np.maximum(np.sin(p),E))),
 'ellip': lambda a: (lambda p: 1/np.sqrt(np.cos(p)**2+np.sin(p)**2/a**2)),
}
for d in [5,8,12,20]:
    for name, S in shapes.items():
        out=[]
        for a in [0.05,0.2,1,5,20]:
            s,psi,phi = lp(S(a), d, nphi=150, nth=150, nt=600)
            out.append(round(s,4))
        print(d, name, out, flush=True)
