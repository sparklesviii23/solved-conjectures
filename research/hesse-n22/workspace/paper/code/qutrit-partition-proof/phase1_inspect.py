import numpy as np
from phase1 import *
cases, allr = load_cases()
rows=[]
for name,R in cases:
    rho,mn,dl=one_step(R,1,0.30,"polar"); m,D=marginals(R,1)
    G=abs(R.conj()@R.T); np.fill_diagonal(G,0)
    rows.append((rho,name[:46],round(mn,5),round(dl,4),round(G.max(),4),int((D<1e-9).sum()),round(m[m>1e-13].min(),6)))
rows.sort()
for r in rows[::4]: print(r)
print("count rho in [0.999,1.001]:",sum(0.999<r[0]<1.001 for r in rows))
# all 1056 saved frames at the two best settings
for eta,kind in ((0.30,"polar"),(0.25,"clock")):
    rh=[]
    for k,R in allr.items():
        try: rh.append(one_step(R,1,eta,kind)[0])
        except Exception: rh.append(np.inf)
    rh=np.array(rh); print(kind,eta,"all saved frames: pass",int((rh<=1).sum()),"/",len(rh),"max rho",rh.max(),"count>1.001",int((rh>1.001).sum()))
