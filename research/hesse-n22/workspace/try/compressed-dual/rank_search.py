from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent / "verify_compressed.pyz"))
from ranked import *
import numpy as np
from scipy.optimize import linprog
def model(d,v,q):
    n=d*d;vec=[];rhs=[]
    for k in range(n+1):
        z=np.linspace(max(0,1-(n-k)/d),min(1,k/d),201)
        ps=z/k if k else 0;rs=(1-z)/(n-k) if k<n else 0
        w,u,A,B,_=map(float,data(d));R=d/(1-v)-(d-1)
        g=(w-v+3*u*v*(z*ps+(1-z)*rs))*(1+(R-1)*z)+v*(R*z*ps*(A*ps+B)+(1-z)*rs*(A*rs+B))
        mat=[]
        for row in np.eye(n+1):
            s,b=coefficients(d,v,q,k,row[0],row[1:])
            mat.append(b+d*(sum(s[:k])*ps+sum(s[k:])*rs))
        vec.extend(np.stack(mat,axis=1));rhs.extend(g)
    M=np.array(vec);rhs=np.array(rhs);md=np.diff(np.eye(n+1),axis=0)
    lp=linprog([0]*(n+1)+[-1],A_ub=np.vstack([np.c_[M,np.ones(len(M))],np.c_[md,np.zeros(len(md))]]),b_ub=np.r_[rhs,np.zeros(n)],bounds=[(0,.03)]*(n+1)+[(None,None)],method='highs')
    if not lp.success:return None
    vals=[F(round(x*10**10),10**10) for x in lp.x[:-1]]
    try:verify(d,F(str(v)),F(str(q)),vals[0],vals[1:])
    except AssertionError:return None
    return vals
if __name__=='__main__':
 import json
 from pathlib import Path
 out={}
 for d in [3,4]:
    best=0
    for q in [.04,.1,.2,.4,.8]:
        a,b=(.67050,.6715) if d==3 else (.560974,.5615)
        for _ in range(17):
            v=round((a+b)/2,11);res=model(d,v,q)
            if res is None:b=v
            else:
                a=v
                if v>best:
                    best=v;out[d]=[str(v),str(q),*[str(z) for z in res]]
        print(d,q,best,flush=True)
    (Path(__file__).parent/'ranked_constants.json').write_text(json.dumps(out,indent=2))
