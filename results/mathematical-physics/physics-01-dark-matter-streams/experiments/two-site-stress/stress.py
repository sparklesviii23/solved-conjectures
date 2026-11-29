"""Synthetic two-site mass recovery; no inter-line or phase calibration used."""
import csv
from pathlib import Path
import numpy as np
from earth_motion import C_LIGHT, F_REF, YEAR, SID, V1, DELTA, velocities

REPS=2000
SIGMA=.001
rng=np.random.default_rng(51462)
day=np.arange(1080)
times=SID*(day+rng.random(day.size))
site_noise=rng.normal(0,SIGMA,(day.size,REPS))-rng.normal(0,SIGMA,(day.size,REPS))

def rms(x):
    return np.sqrt(np.mean(x*x))

def basis(t,harmonics=0):
    omega=2*np.pi/SID
    omega_y=2*np.pi/YEAR
    tau=(t-t.mean())/YEAR
    cols=[np.ones(len(t)),tau,np.sin(omega*t),np.cos(omega*t)]
    for j in range(1,harmonics+1):
        for om in [omega-j*omega_y,omega+j*omega_y]:
            cols.extend([np.sin(om*t),np.cos(om*t)])
    return np.column_stack(cols)

def projector(X,x):
    return x-X@np.linalg.lstsq(X,x,rcond=None)[0]

def observations(t,ecc,lon=np.pi):
    a=velocities(t,45,ecc)
    b=velocities(t,45,ecc,longitude=lon)
    K=F_REF/C_LIGHT**2
    z=K*((a*a).sum(1)-(b*b).sum(1))/2
    common=.10*np.sin(2*np.pi*t/SID)+.15*np.cos(2*np.pi*(1/SID-1/YEAR)*t)
    # Simulated difference from the original kinetic formula, not design z.
    fa=K/2*((V1-a)**2).sum(1)+common+.03+.05*t/YEAR
    fb=K/2*((V1-b)**2).sum(1)+common-.09-.08*t/YEAR
    y=fa-fb
    q=2*np.pi*t/SID
    assert np.max(abs(projector(np.column_stack([np.cos(q),np.sin(q)]),(a-b))))<1e-10
    assert np.max(abs(projector(basis(t),y-z)))<1e-10
    return z,y

rows=[]
def add(kind,t,ecc,harmonics,name='',drift=None,longitude=np.pi):
    z,y=observations(t,ecc,longitude)
    zp=projector(basis(t,harmonics),z)
    n=len(t)
    drift=np.zeros(n) if drift is None else drift(zp,t)
    d=dict(kind=kind,scenario=name,pairs=n,eccentricity=ecc,
           protected_annual_sideband_orders=harmonics,
           template_rms_mHz=1000*rms(zp),injected_differential_drift_rms_mHz=1000*rms(drift))
    if np.linalg.norm(zp)<1e-10:
        assert np.max(abs(projector(basis(t,harmonics),z)))<1e-11
        d.update(predicted_sd_pct='unidentifiable',bias_pct='unidentifiable',mc_rmse_pct='unidentifiable')
    else:
        weight=zp/(zp@zp)
        assert abs(weight@projector(basis(t,harmonics),y)-1)<1e-8
        e=weight@(projector(basis(t,harmonics),y)[:,None]+drift[:,None]+site_noise[:n])-1
        d.update(predicted_sd_pct=100*np.sqrt(2)*SIGMA/np.linalg.norm(zp),
                 bias_pct=100*(weight@drift),mc_rmse_pct=100*rms(e))
    rows.append(d)
    return d

t=times[:360]
add('calibration',t,.0167,0,'one resolved line; no gap or phase; differential offset/trend/daily allowed')
for mHz in [.05,.15,1.,3.]:
    r=add('systematic',t,.0167,0,f'{mHz:g} mHz differential drift, aligned with mass template',
          lambda p,t,m=mHz:(m/1000)*p/rms(p))
    assert np.isclose(r['bias_pct'],100*mHz/r['template_rms_mHz'])
def orthogonal(p,t):
    q=np.sin(2*np.pi*(1/SID-1/YEAR)*t)
    q=q-p*(p@q)/(p@p)
    return .001*q/rms(q)
assert abs(add('systematic',t,.0167,0,'1 mHz differential drift orthogonal to mass template',orthogonal)['bias_pct'])<1e-10
add('rank control',t,0,1,'circular: fit both fundamental sidebands')
for n in [360,1080]:
    for k in [0,1,2]:
        add('stress fit',times[:n],.0167,k,f'Kepler orbit: fit sidebands up to order {k}')
for angle in [0,30,60,90,180]:
    add('geometry',t,.0167,0,f'site longitude separation {angle} degrees',longitude=np.deg2rad(angle))
# Exact alias fixture: an arbitrary differential drift cancels 5% of true mass template.
z,y=observations(t,.0167)
q=projector(basis(t),z)
a=np.linalg.lstsq(basis(t),z,rcond=None)[0]
assert np.max(abs(y-(y+.05*z-.05*(basis(t)@a)-.05*q)))<1e-12

# Multi-site and multi-line alias when a common annual component is
# permitted in stream momentum. This checks absolute lines after changing
# one shared drift and one constant calibration offset per site.
t=times[:360]
o=velocities(t,0,daily=False)
x=1.05
site_inputs=[(45,0),(-30,1.2),(0,2.8),(75,4.5)]
r=[velocities(t,la,longitude=lo)-o for la,lo in site_inputs]
def solar_stream_line(m,w,r):
    return F_REF/C_LIGHT**2*(np.sum(w*w,axis=-1)/(2*m)
            -np.sum(w*(o+r),axis=-1)+m*np.sum((o+r)**2,axis=-1)/2)
# Use a second momentum with constant difference. Its common kinetic
# intercept change is not generally shared; the one-line theorem is tested
# on each line separately, not on the pair with trusted absolute gap.
for w in [V1,V1+DELTA]:
    common_delta=solar_stream_line(x,w+(x-1)*o,0)-solar_stream_line(1.,w,0)
    for ri in r:
        d=solar_stream_line(x,w+(x-1)*o,ri)-solar_stream_line(1.,w,ri)
        offset=(x-1)*F_REF/(2*C_LIGHT**2)*np.sum(ri*ri,axis=1)
        assert np.max(abs(d-common_delta-offset))<1e-11

with Path(__file__).with_name('stress-results.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
for row in rows:
    print(row)
