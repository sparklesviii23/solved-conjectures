from cert import *
import tables
from normalized import fit
import numpy as np
from functools import lru_cache
import os
@lru_cache(None)
def rule(file):
    v,T=load(file);return v,T,np.array(T,float)
def check(task):
    file,ml,mh,N,K=task
    os.environ['K']=str(K)
    os.environ['LPITERS']='60'
    v,T,t=rule(file)
    ml,mh=map(lambda z:F(str(z)),(ml,mh))
    m,mx,nodes,zz,S=fit(t,float(v),float(ml),float(mh),N,N,save=True)
    name='norm%s_%s_%s_%s_%s'%(file,ml,mh,N,K)
    print(name,'lp',m,'viol',mx,flush=True)
    if m<=max(1e-6,3*mx):return False
    scale=10**11
    P=[F(j,3*N) for j in range(N+1)]
    S=[F(round(x*scale),scale) for x in S];S[0]=ml;S[-1]=(3/(1-v)-2)*ml
    c=[round(float(x)*scale) for x in zz]
    assert len(c)==5*len(nodes)+4
    for frac in [0.26,0.31,0.15]:
        vals=[c[5*i:5*i+5] for i in range(len(nodes))]
        for r in vals:r[0]-=round(frac*m*scale)
        d=dict(v=str(v),ml=str(ml),mh=str(mh),P=list(map(str,P)),S=list(map(str,S)),nodes=nodes,values=vals,scale=scale,normalized=True,K=str(K),multipliers=[str(F(c[k],scale)) for k in (-3,-2,-4)],file=file)
        try:tables.verify(d,T)
        except (AssertionError,ArithmeticError) as err:
            print(name,'rejected',repr(err),flush=True);continue
        Path('bands').mkdir(exist_ok=True)
        Path('bands',name.replace('/','-')+'.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
        return True
    return False
if __name__=='__main__':print(check([*sys.argv[1:4],int(sys.argv[4]),float(sys.argv[5])]))
