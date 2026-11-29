"""Matched synthetic comparisons of daily-drift rejection. NumPy only."""
import csv
from pathlib import Path
import numpy as np
from earth_motion import velocities, SID, YEAR, TILT, V1, F_REF, C_LIGHT

W = 2*np.pi/SID
A = 2*np.pi/YEAR
M = W-A
P = W+A
K = F_REF/C_LIGHT**2
N = 4000
SIGMA = .001
rng = np.random.default_rng(8831)
t_all = SID*(np.arange(1080)+rng.random(1080))
diff_noise = rng.normal(0, SIGMA, (1080,N)) - rng.normal(0,SIGMA,(1080,N))
rows=[]

def harmonics(t,w):
    return np.column_stack([np.cos(w*t),np.sin(w*t)])

def residual(X,y):
    return y-X@np.linalg.lstsq(X,y,rcond=None)[0]

def one(n,e,scheme,noise_name):
    t=t_all[:n]
    ba=velocities(t,45,e)
    bb=velocities(t,45,e,longitude=np.pi)
    z=K*(np.sum(ba**2,axis=1)-np.sum(bb**2,axis=1))/2
    y=K*(np.sum((V1-ba)**2,axis=1)-np.sum((V1-bb)**2,axis=1))/2 + .2 + .03*t/YEAR
    X=np.column_stack([np.ones(n), (t-t.mean())/YEAR, harmonics(t,W)])
    if scheme != 'all':
        X=np.column_stack([X,harmonics(t,M)])
    if scheme == 'notch both':
        X=np.column_stack([X,harmonics(t,P)])
    drift=np.zeros(n)
    if noise_name=='solar-day':
        drift=.020*np.cos(M*t+.43)
    if noise_name=='solar-day with seasonal amplitude':
        drift=.020*np.cos(M*t+.43)*(1+.10*np.cos(2*A*t-.43))
    q=residual(X,z)
    d={'pairs':n,'eccentricity':e,'fit':scheme,'differential_drift':noise_name,
       'template_rms_mHz':float(np.linalg.norm(q)*1000/np.sqrt(n))}
    if np.linalg.norm(q)<1e-9:
        d.update(bias_pct='unidentifiable',predicted_sd_pct='unidentifiable',mc_rmse_pct='unidentifiable')
    else:
        w=q/(q@q)
        assert abs(w@residual(X,y)-1)<1e-9
        bias=w@drift
        err=w@diff_noise[:n]+bias
        d.update(bias_pct=float(100*bias),predicted_sd_pct=float(100*SIGMA*np.sqrt(2)/np.linalg.norm(q)),mc_rmse_pct=float(100*np.sqrt(np.mean(err**2))))
        if scheme != 'all' and noise_name=='solar-day': assert abs(bias)<1e-9
    if e==0:
        R=.4651*np.cos(np.pi/4)
        theory=K*29.79*R*((1+np.cos(TILT))*np.cos(M*t)+(np.cos(TILT)-1)*np.cos(P*t))
        assert np.max(np.abs(theory-z))<1e-11
    rows.append(d)

for n in [360,1080]:
    for e in [0,.0167]:
        for scheme in ['all','notch solar-day','notch both']:
            for noise in ['none','solar-day','solar-day with seasonal amplitude']:
                one(n,e,scheme,noise)
with Path(__file__).with_name('notch-results.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
print('upper/lower sideband magnitude', (1-np.cos(TILT))/(1+np.cos(TILT)))
for d in rows:
    if d['pairs']==360 and d['eccentricity']>.01: print(d)
