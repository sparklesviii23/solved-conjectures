import numpy as np, sys
from lp1 import lp
E=1e-300
cyl = lambda a: (lambda p: np.minimum(1/np.maximum(np.cos(p),E), a/np.maximum(np.sin(p),E)))
d=int(sys.argv[1]); 
for a in [0.02,0.05,0.1]:
  for res in [(150,150,600),(300,300,1500)]:
    s,psi,phi = lp(cyl(a), d, nphi=res[0], nth=res[1], nt=res[2])
    nz = phi[psi>1e-6]
    print(d,a,res,round(s,6),'support phi in', (nz.min().round(3), nz.max().round(3)) if len(nz) else None, 'atan a',round(np.arctan(a),3), flush=True)
