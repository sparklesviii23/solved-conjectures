"""Find rational separating multipliers for a one-dimensional trace cover."""
from scipy.optimize import minimize
import numpy as np,json
from pathlib import Path
def candidates(d,v,w,N):
    z=1-v/((1+(d-2)*w)/(d-1))
    m=1-z/(v*np.sqrt(1-z))
    t=(1-v)/d;R=1/t-d+1;L=1-(d-1)*t
    lam=1/R;P=1+lam/(d-1)
    U=t*(1+lam*v);V=2*(1+lam)*L
    ret=[]
    for k in range(N):
        lo=1+(R-1)*k/N;hi=1+(R-1)*(k+1)/N;err=4*(1+lam)*t*(R-lo)
        ss=np.clip(np.array([1.,hi,(U*R+V-err)/(U+V)]),1,hi)
        ff=np.minimum(U*(R-ss),err+V*(ss-1))
        def vals(h):
            mu,nu,T=h
            return np.r_[mu*d+nu*P-d*d*T,T-np.maximum(0,m*ss+mu+nu*ff)**2/(4*ss)]
        ans=minimize(lambda h:-vals(h)[0],np.array([m,0.,m*m]),constraints=[dict(type='ineq',fun=lambda h:vals(h)[1:])],bounds=[(-4,4),(0,5),(0,5)],method='SLSQP',options={'ftol':1e-12})
        ret.append([*map(lambda x:round(float(x),9),ans.x[:2]),float(vals(ans.x)[0])])
    return ret
if __name__=='__main__':
    cases=[]
    for d,w,lo,hi in [(3,np.sqrt(2/3),.59436,.602),(4,None,.49546,.51),(4,.67058554076,.51948,.53)]:
        if w is None:w=cases[0][1]
        for i in range(12):
            v=(lo+hi)/2;rec=candidates(d,v,w,20)
            if min(r[2] for r in rec)>1e-7:lo=v
            else:hi=v
        v=np.floor(lo*1e6)/1e6
        rec=candidates(d,v,w,20)
        print(d,w,v,min(r[2] for r in rec),flush=True)
        cases.append((d,v,rec))
    Path(__file__).with_name('dispersion.json').write_text(json.dumps(cases))
