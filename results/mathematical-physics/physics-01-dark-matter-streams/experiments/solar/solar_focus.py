"""Reproduce the circular-Earth, solar-point-mass inverse-design check.
Requires numpy, scipy. Synthetic centre readings, not instrument performance.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.optimize import least_squares, differential_evolution

YEAR=365.256
SID=0.9972695663
C=299792.458
AO=29.7847
AA=4*AO**2   # GM_sun / AU = circular orbital speed squared
F0=1e8
C0=F0/C**2
ETA=.4651/np.sqrt(2)
EPS=np.deg2rad(23.44)
SIGMA=np.sqrt(2)*.001
rng=np.random.default_rng(176402)
t=SID*(np.arange(360)+rng.random(360))
EC=.0167 if '--eccentric' in sys.argv else 0.0
M=2*np.pi*t/YEAR
E=M.copy()
for _ in range(10):
    E -= (E-EC*np.sin(E)-M)/(1-EC*np.cos(E))
theta=np.arctan2(np.sqrt(1-EC**2)*np.sin(E),np.cos(E)-EC)
G=1+EC*np.cos(theta)
s=2*np.pi*t/SID
e=np.column_stack((np.cos(theta),np.sin(theta),0*theta))
o=AO/np.sqrt(1-EC**2)*np.column_stack((-np.sin(theta),np.cos(theta)+EC,0*theta))
r=2*ETA*np.column_stack((-np.sin(s),np.cos(EPS)*np.cos(s),np.sin(EPS)*np.cos(s)))
X=np.column_stack((np.ones(len(t)), (t-t.mean())/YEAR,np.cos(s),np.sin(s)))
Q=np.linalg.qr(X)[0]
def P(x):
    return x-Q@(Q.T@x)
def velocity(u,point=True):
    if not point:
        return np.broadcast_to(u,e.shape)
    V=np.linalg.norm(u)
    h=u/V
    Y=AA*G/((1-EC**2)*V*V*np.maximum(1-e@h,1e-14))
    # Rationalize 1-sqrt(1+Y) for numerical precision.
    return u-(.5*V*Y/(1+np.sqrt(1+Y)))[:,None]*(e-h)
def column(u,point=True):
    vv=velocity(u,point)
    if point:
        assert np.max(abs(np.sum(vv*vv,axis=-1)-(u@u+AA/2*G/(1-EC**2))))<1e-5
    return P(C0*np.sum((o-vv)*r,axis=1))

def pull(u,y):
    z=column(u)
    return z@y/(z@z)
def fit_given_x(x,y,direction):
    lb=np.array([-450,-450,1.]); ub=np.array([450,450,450.])
    if direction<0:
        lb[2],ub[2]=-450,-1
    def dis(u):
        return np.sum((x*column(u)-y)**2)
    res=differential_evolution(dis,list(zip(lb,ub)),maxiter=100,tol=1e-10,seed=218)
    return np.sqrt(res.fun/len(t))*1000

def run():
    rows=[]
    for name,u in [('moderate oblique',[140,-100,45]), ('polar',[0,0,200]), ('near ecliptic',[180,0,8]), ('fast oblique',[240,220,210])]:
        u=np.array(u,dtype=float)
        z=column(u)
        flat=column(u,False)
        # Local mass uncertainty after profiling 3 unknown velocity coordinates.
        Ju=np.column_stack([ (column(u+du)-column(u-du))/.02 for du in .01*np.eye(3)])
        Js=np.linalg.svd(Ju,full_matrices=False)
        U=Js[0][:,Js[1]>Js[1][0]*1e-7]
        zrem=z-U@(U.T@z)
        ans=dict(geometry=name, fixed_flow_template_rms_mHz=1000*np.sqrt(np.mean(z*z)),
                 ignored_solar_focus_bias_pct=100*((flat@z)/(flat@flat)-1),
                 local_profile_sd_pct=100*SIGMA/np.linalg.norm(zrem),
                 profiled_plus_1pct_min_rms_mHz=min(fit_given_x(1.01,z,k) for k in [-1,1]),
                 profiled_plus_5pct_min_rms_mHz=min(fit_given_x(1.05,z,k) for k in [-1,1]))
        # Fit a small ensemble from the correct local basin, with p unconstrained locally.
        yy=z[:,None]+P(rng.normal(0,SIGMA,(len(t),300)))
        aa=[]
        for v in yy.T:
            res=least_squares(lambda a:(a[0]*column(a[1:])-v)/SIGMA,
                              np.r_[1.0,u], x_scale=[1,100,100,100],
                              max_nfev=100,bounds=([.5,-500,-500,-500],[1.5,500,500,500]))
            aa.append(res.x[0])
        ans['local_fit_300_mc_rmse_pct']=100*np.sqrt(np.mean((np.array(aa)-1)**2))
        rows.append(ans); print(ans,flush=True)
    with Path(__file__).with_name('solar-results-elliptic.csv' if EC else 'solar-results.csv').open('w') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0]); writer.writeheader(); writer.writerows(rows)

if __name__=='__main__':
    run()
