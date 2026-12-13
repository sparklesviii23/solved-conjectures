from curvature import *
from full_sdp import FullSDP
for name,r in frames():
    res=run(name,r)
    if res is None:continue
    z,gap=res
    n=len(r)
    W=r*np.sqrt(3/n)
    engine=FullSDP(n)
    v=setup(r)[2]
    for step in (0.,.005,.01,.02,.05,.1):
        a,b,d=np.linalg.svd(W+step*z,full_matrices=False)
        val=engine.solve(proj(a@d))
        print("step",step,"threshold",round(val,10),"drop / t^2",round((v-val)/step**2,8) if step else "-",engine.last_status[0])
