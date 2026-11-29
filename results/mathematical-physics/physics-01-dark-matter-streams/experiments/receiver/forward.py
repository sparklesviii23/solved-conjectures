"""Finite adversarial sweep; NumPy and SciPy. Point Sun; elliptic Earth."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.special import ndtr

YEAR, SID, ECC = 365.256, .9972695663, .0167
VO, GM_R, LIGHT = 29.7847, 29.7847**2, 299792.458
OBL = np.deg2rad(23.44)
S = 2*np.pi/SID
Y = 2*np.pi/YEAR
SOLAR = S-Y
P = Path(__file__).parent
N = 360
F0 = 100e6
SIG = np.sqrt(2)*.001
rng = np.random.default_rng(86411)

def sphere(u):
    a,l,b = np.moveaxis(u,-1,0)
    return (250*a)[...,None]*np.stack([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)],axis=-1)
class Model:
    def __init__(self,t,basis):
        mean = Y*t
        E = mean.copy()
        for _ in range(7):
            E -= (E-ECC*np.sin(E)-mean)/(1-ECC*np.cos(E))
        self.rho=1-ECC*np.cos(E)
        self.e=np.stack([(np.cos(E)-ECC)/self.rho,np.sqrt(1-ECC**2)*np.sin(E)/self.rho,0*t],1)
        self.o=VO/np.sqrt(1-ECC**2)*np.stack([-self.e[:,1],self.e[:,0]+ECC,0*t],1)
        self.r=2*.4651/np.sqrt(2)*np.stack([-np.sin(S*t),np.cos(OBL)*np.cos(S*t),np.sin(OBL)*np.cos(S*t)],1)
        X=[np.ones(N),(t-t.mean())/YEAR,np.sin(S*t),np.cos(S*t)]
        if basis=='plus solar-day':
            X.extend([np.sin(SOLAR*t),np.cos(SOLAR*t)])
        A,d,_=np.linalg.svd(np.stack(X,axis=1),full_matrices=False)
        self.Q=A[:,d>d[0]*1e-10]
        self.k=F0/LIGHT**2
        self.a=4*GM_R/self.rho
    def project(self,Z):
        return Z-(Z@self.Q)@self.Q.T
    def f(self,params):
        u=sphere(params)
        v=250*np.asarray(params)[...,0]
        h=u/v[...,None]
        q=1-h@self.e.T
        assert np.all(q>0)
        R=self.a/(v[...,None]**2*q)
        shift=-.5*v[...,None]*R/(1+np.sqrt(1+R))
        e_r=np.sum(self.e*self.r,axis=1)
        h_r=h@self.r.T
        o_r=np.sum(self.o*self.r,axis=1)
        return self.project(self.k*(o_r-u@self.r.T-shift*(e_r-h_r)))

def box(sign):
    q0,q1 = np.deg2rad([3,90])
    if sign>0: return ([.32,-4*np.pi,q0],[2.,4*np.pi,q1])
    return ([.32,-4*np.pi,-q1],[2.,4*np.pi,-q0])

def loops():
    # Four annual-phase profiles with identical N, same site geometry.
    day=np.arange(N)
    schedule={
        'year, varied sidereal':SID*(day+rng.random(N)),
        'year, balanced quadratures':SID*(day+((day//1)%4)/4+.125),
        'year, fixed sidereal':SID*(day+.37),
        'year, fixed solar time':2*np.pi/SOLAR*(day+.37),
        '90 days, four pairs/day':SID*np.arange(N)/4
    }
    target = np.array([[v/250,lo,np.deg2rad(lat)] for v in [100,200,350,475] for lo in np.arange(0,2*np.pi,np.pi/2) for lat in [-85,-45,-12,-4,4,12,45,85]])
    background = np.array([[v/250,lo,np.deg2rad(lat)] for v in [80,110,170,250,375,500] for lo in np.arange(0,2*np.pi,np.pi/6) for lat in [-89,-65,-40,-25,-12,-6,-3,3,6,12,25,40,65,89]])
    rows=[]
    for name,t in schedule.items():
        for basis in ['standard','plus solar-day']:
            model=Model(t,basis)
            bank=model.f(background)
            for truth in target:
                y=model.f(truth)
                for dx in [.99,1.01]:
                    d=np.linalg.norm(dx*bank-y,axis=1)
                    starts=[truth]
                    for sign in [-1,1]:
                        ids=np.flatnonzero(background[:,-1]*sign>0)
                        idx=ids[np.argsort(d[ids])[:3]]
                        starts.extend(background[idx])
                    best=None
                    for x0 in starts:
                        sign=np.sign(x0[-1])
                        # Bound each physically declared hemisphere; translate the
                        # periodic longitude far outside the initial bank.
                        fit=least_squares(lambda x: (dx*model.f(x)-y)*1000,x0,
                            bounds=box(sign),x_scale=[1,1,.5],max_nfev=65,
                            ftol=1e-10,xtol=1e-10,gtol=1e-10)
                        val=np.linalg.norm(fit.fun)/np.sqrt(N)
                        if best is None or val<best[0]:
                            best=(val,fit.x,fit.nfev)
                    d,x,n=best
                    diff=dx*model.f(x)-y
                    assert np.isclose(np.linalg.norm(diff)*1000/np.sqrt(N),d)
                    assert np.max(abs((y+diff/2)-(y+diff-diff/2)))<1e-12
                    # For these two *fixed* alternative means and no other drift,
                    # optimal equal-prior discrimination error in white noise.
                    err=ndtr(-np.linalg.norm(diff)/(2*SIG))
                    rows.append(dict(schedule=name,nuisance=basis,true_speed_kms=truth[0]*250,
                        true_lon_deg=np.rad2deg(truth[1]),true_lat_deg=np.rad2deg(truth[2]),
                        forced_mass_pct=(dx-1)*100,rival_speed_kms=x[0]*250,
                        rival_lon_deg=np.rad2deg(x[1])%360,rival_lat_deg=np.rad2deg(x[2]),
                        residual_mHz_rms=d,tie_drift_per_world_mHz_rms=d/2,
                        best_case_pair_error_pct=100*err))
            current=[r for r in rows if r['schedule']==name and r['nuisance']==basis]
            v=np.array([r['residual_mHz_rms'] for r in current])
            print(name,basis,len(v),np.min(v),np.median(v),np.max(v),flush=True)
    with (P/'cases.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    return rows

if __name__=='__main__': loops()
