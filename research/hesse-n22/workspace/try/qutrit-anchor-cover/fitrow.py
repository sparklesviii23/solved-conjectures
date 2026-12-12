from row import *
import os
import numpy as np
from scipy.optimize import linprog
def fit(obj,I,box):
    al,ah,tl,th=box
    s=np.array(I,float);n=s.shape[1]-5
    axes=[[1-a,T-a,F(1,3)-a,F(1,3)] for a,T in product([al,ah],[tl,th])]
    G=np.vstack([np.column_stack([s[:,:n],np.zeros(len(s))]),np.column_stack([-np.array(axes,float),np.zeros((4,n-4)),np.ones(4)])])
    net=[];out=[]
    for u,C in linear(obj,box):
        b=np.r_[s[:,n:]@np.array(u,float)-float((1-al)*u[-1]),np.zeros(4)]
        sol=linprog([0]*n+[-1],G,b,bounds=[(-1000,1000)]*4+[(0,1000)]*(n-4)+[(-1000,1000)],method='highs',options={'primal_feasibility_tolerance':1e-9})
        assert sol.success
        z=sol.x[:n].copy()
        z[4:]=np.maximum(z[4:],0)
        z[0]-=np.max(G[:len(s),:n]@z-b[:len(s)])+1e-8
        out.append([str(F(round(x*10**10),10**10)) for x in z])
        net.append(float(C)+81*sol.x[-1])
    print('box',list(map(str,box)),'net',np.round(net,6),flush=True)
    return dict(box=list(map(str,box)),lower=out)
if __name__=='__main__':
    data=load(sys.argv[1]);obj=Change(data)
    for s in sys.argv[2:]:
        box=list(map(F,s.split(',')))
        I=list(fast_inequalities(obj,box[0],1))
        rec=fit(obj,I,box)
        if os.getenv('SAVE'):
            check_row(data,rec)
            Path(os.getenv('SAVE')+'.json').write_text(json.dumps(rec,separators=(',',':'))+'\n')
