"""Jointly optimize true and false incoming velocities, seeded by grid witnesses."""
import csv
import numpy as np
from scipy.optimize import least_squares
from scipy.special import ndtr
from profile import Model, box, SID, N, SIG, SOLAR, P

rng=np.random.default_rng(86411)
day=np.arange(N)
schedules={
 'year, varied sidereal':SID*(day+rng.random(N)),
 'year, balanced quadratures':SID*(day+((day//1)%4)/4+.125),
 'year, fixed sidereal':SID*(day+.37),
 'year, fixed solar time':2*np.pi/SOLAR*(day+.37),
 '90 days, four pairs/day':SID*np.arange(N)/4
}
def u(speed,lo,lat):
    return np.array([float(speed)/250,np.deg2rad(float(lo)),np.deg2rad(float(lat))])
rows=[]
with (P/'cases.csv').open() as f:
    cases=list(csv.DictReader(f))
for schedule,t in schedules.items():
    for basis in ['standard','plus solar-day']:
        mod=Model(t,basis)
        pool=[c for c in cases if c['schedule']==schedule and c['nuisance']==basis]
        best=None
        for row in sorted(pool,key=lambda x:float(x['residual_mHz_rms']))[:16]:
            a=u(row['true_speed_kms'],row['true_lon_deg'],row['true_lat_deg'])
            b=u(row['rival_speed_kms'],row['rival_lon_deg'],row['rival_lat_deg'])
            sides=[box(np.sign(x[-1])) for x in (a,b)]
            lo,hi=np.concatenate([x[0] for x in sides]),np.concatenate([x[1] for x in sides])
            m=1+float(row['forced_mass_pct'])/100
            def diff(x): return m*mod.f(x[3:])-mod.f(x[:3])
            fit=least_squares(lambda x:diff(x)*1000,np.clip(np.r_[a,b],lo,hi),
                  bounds=(lo,hi),x_scale=[1,1,.5]*2,max_nfev=400,ftol=1e-11,gtol=1e-12,xtol=1e-11)
            dist=np.linalg.norm(diff(fit.x))/np.sqrt(N)*1000
            if best is None or dist<best[0]:
                best=(dist,fit.x,m,fit.status)
        dist,x,m,status=best
        drift=dist/2
        err=100*ndtr(-dist*np.sqrt(N)/(2000*SIG))
        record={'schedule':schedule,'nuisance':basis,'residual_mHz_rms':dist,
          'tie_drift_per_world_mHz_rms':drift,'best_case_pair_error_pct':err,
          'true_speed_kms':x[0]*250,'true_lon_deg':np.rad2deg(x[1])%360,
          'true_lat_deg':np.rad2deg(x[2]),'rival_speed_kms':x[3]*250,
          'rival_lon_deg':np.rad2deg(x[4])%360,'rival_lat_deg':np.rad2deg(x[5]),
          'forced_mass_pct':(m-1)*100,'optimizer_exit_status':status}
        rows.append(record)
        print(record,flush=True)
with (P/'offgrid-witnesses.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
