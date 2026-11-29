"""Earth-motion synthetic two-stream experiment. Only dependency: numpy."""
import csv
from pathlib import Path
import numpy as np

C_LIGHT = 299792.458
F_REF = 100e6
SID = 0.9972695663
YEAR = 365.256
TILT = np.deg2rad(23.44)
SEED = 83291
SIGMA = .001
REPS = 2000
V1 = np.array([140.,-100.,45.])
DELTA = np.array([0.,0.,20.])
D_NORM = np.linalg.norm(DELTA)
H = DELTA/D_NORM
U = np.linalg.svd(H[None, :], full_matrices=True)[2][1:].T
P0 = -DELTA/2
BETA = H @ V1 + D_NORM/2

def velocities(t, latitude, eccentricity=.0167, daily=True, longitude=0.):
    mean = 2*np.pi*t/YEAR
    ecc = mean.copy()
    for _ in range(8):
        ecc -= (ecc-eccentricity*np.sin(ecc)-mean)/(1-eccentricity*np.cos(ecc))
    nu = np.arctan2(np.sqrt(1-eccentricity**2)*np.sin(ecc), np.cos(ecc)-eccentricity)
    A = 29.79/np.sqrt(1-eccentricity**2)
    orbit = A*np.stack((-np.sin(nu),eccentricity+np.cos(nu),0*nu),axis=1)
    R = .4651*np.cos(np.deg2rad(latitude)) if daily else 0.
    phase = 2*np.pi*t/SID + longitude
    spin = R*np.stack((-np.sin(phase),np.cos(phase)*np.cos(TILT),
                       np.cos(phase)*np.sin(TILT)),axis=1)
    return orbit + spin

def design(t,b,sideband_drift=False):
    tau = (t-YEAR/2)/YEAR
    K = F_REF/C_LIGHT**2
    X = np.column_stack((np.ones(len(t)),tau,-K*b@U))
    if sideband_drift:
        for freq in [1/SID,1/SID-1/YEAR,1/SID+1/YEAR]:
            X = np.column_stack((X,np.cos(2*np.pi*freq*t),np.sin(2*np.pi*freq*t)))
    z = K*((b*b).sum(axis=1)/2-BETA*(b@H))
    return X,z

def truth(t,b):
    # First-line offset to the nominal 100 MHz. Absolute line and rest frequency
    # differ by unknown common calibration. Remove only the known affine gap term.
    f = F_REF*((V1-b)**2).sum(axis=1)/(2*C_LIGHT**2)
    drift = .37 + .2*((t-YEAR/2)/YEAR)
    corrected = f+drift+F_REF*(b@P0)/C_LIGHT**2
    # Verify the declared trusted gap with a direct forward second-line calculation.
    gap = F_REF*(((V1+DELTA-b)**2).sum(axis=1)-((V1-b)**2).sum(axis=1))/(2*C_LIGHT**2)
    assert np.allclose(gap,F_REF*D_NORM*(BETA-b@H)/C_LIGHT**2,atol=1e-12,rtol=0)
    return corrected

def run():
    rng = np.random.default_rng(SEED)
    days = np.arange(360)
    fixed = SID*(days+.4)
    varied = SID*(days+rng.random(len(days)))
    noise = rng.normal(0,SIGMA,(len(days),REPS))
    bad_idx = rng.integers(0,len(days),REPS)
    contaminated = noise.copy()
    contaminated[bad_idx,np.arange(REPS)] += rng.choice([-1,1],REPS)*.25
    scenarios = [
        ("Kepler orbit only", varied, 45, .0167, False, False),
        ("45 deg, fixed sidereal time", fixed, 45, .0167, True, False),
        ("Equator, varied sidereal time", varied, 0, .0167, True, False),
        ("45 deg, varied sidereal time", varied, 45, .0167, True, False),
        ("75 deg, varied sidereal time", varied, 75, .0167, True, False),
        ("Pole, varied sidereal time", varied, 90, .0167, True, False),
        ("45 deg, circular orbit", varied, 45, 0, True, False),
        ("45 deg, circular orbit + free daily and sideband drift", varied, 45, 0, True, True),
    ]
    rows=[]
    for name,t,lat,e,rot,sd in scenarios:
        b=velocities(t,lat,e,rot)
        X,z=design(t,b,sd)
        zp=z-X@np.linalg.lstsq(X,z,rcond=None)[0]
        inf=np.linalg.norm(zp)
        y=truth(t,b)
        assert np.max(np.abs(y-z-X@np.linalg.lstsq(X,y-z,rcond=None)[0])) < 1e-10
        row=dict(scenario=name,observations=len(t),projected_mass_template_rms_mHz=inf/np.sqrt(len(t))*1000)
        if inf>1e-8:
            A=np.column_stack((X,z))
            pinv=np.linalg.pinv(A)
            row.update(predicted_clean_sd_pct=100*SIGMA/inf,
                       mc_clean_rmse_pct=100*np.sqrt(np.mean((pinv[-1]@noise)**2)),
                       mc_one_bad_ols_rmse_pct=100*np.sqrt(np.mean((pinv[-1]@contaminated)**2)))
            h=np.sum(A*pinv.T,axis=1)
            residual=contaminated-A@(pinv@contaminated)
            trim=np.argmax(residual**2/(1-h[:,None]),axis=0)
            k=np.arange(REPS)
            err=pinv[-1]@contaminated-pinv[-1,trim]*residual[trim,k]/(1-h[trim])
            row.update(mc_one_bad_trim_rmse_pct=100*np.sqrt(np.mean(err**2)),
                       gross_outlier_found_pct=100*np.mean(trim==bad_idx))
            assert abs(row['mc_clean_rmse_pct']/row['predicted_clean_sd_pct']-1)<.06
        else:
            row.update({k:'unidentifiable' for k in ('predicted_clean_sd_pct','mc_clean_rmse_pct','mc_one_bad_ols_rmse_pct','mc_one_bad_trim_rmse_pct','gross_outlier_found_pct')})
        rows.append(row)
    assert np.all([rows[i]['projected_mass_template_rms_mHz']<1e-7 for i in [0,1,5,7]])
    # Simultaneous sites, same latitude and opposite longitudes. A common daily
    # and sideband systematic is deliberately much larger than the mass signal.
    t=varied
    ba=velocities(t,45)
    bb=velocities(t,45,longitude=np.pi)
    Xa,za=design(t,ba)
    Xb,zb=design(t,bb)
    X=np.column_stack((np.ones(len(t)),(Xa-Xb)[:,2:]))
    z=za-zb
    zp=z-X@np.linalg.lstsq(X,z,rcond=None)[0]
    A=np.column_stack((X,z))
    inv=np.linalg.pinv(A)
    common=.10*np.sin(2*np.pi*t/SID)+.15*np.cos(2*np.pi*(1/SID-1/YEAR)*t)
    ya=truth(t,ba)+common
    yb=truth(t,bb)+common
    baseline=ya-yb+.12
    noise2=rng.normal(0,SIGMA,noise.shape)
    err=inv[-1]@(baseline[:,None]+noise-noise2)-1
    assert abs(inv[-1]@baseline-1)<1e-10
    rows.append(dict(scenario="45 deg dual sites, shared systematic cancelled",observations=2*len(t),
                     projected_mass_template_rms_mHz=1000*np.linalg.norm(zp)/np.sqrt(len(t)),
                     predicted_clean_sd_pct=100*np.sqrt(2)*SIGMA/np.linalg.norm(zp),
                     mc_clean_rmse_pct=100*np.sqrt(np.mean(err**2)),
                     mc_one_bad_ols_rmse_pct='not tested',mc_one_bad_trim_rmse_pct='not tested',
                     gross_outlier_found_pct='not tested'))
    with Path(__file__).with_name('results.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    for row in rows: print(row)

if __name__=="__main__":
    run()
