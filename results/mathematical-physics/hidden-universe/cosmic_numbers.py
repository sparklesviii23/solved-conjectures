"""Numbers for the standard model (flat, matter and Lambda, H0 = 67.7 km/s/Mpc, Omega_m = 0.31)."""
import numpy as np
from scipy.integrate import quad
H0=67.7/3.0857e19; c=2.998e8; G=6.674e-11; ly=9.461e15; Om=.31; Or=9.1e-5; Msun=1.989e30
for nm,o in (('matter+Lambda',0.),('with radiation',Or)):
    eta=lambda a,b:quad(lambda x:1/np.sqrt(o+Om*x+(1-Om-o)*x**4),a,b,limit=400)[0]*c/H0/ly/1e9
    p,fu=eta(0,1),eta(1,np.inf); print('%s: comoving distance seen until today %.1f, seen in the whole future %.1f billion light years'%(nm,p,p+fu))
rhoc=3*H0**2/(8*np.pi*G); rhom=Om*rhoc
for d in (1e-3,1e-5): print('closed universe, excess density %g beyond the horizon: largest radius %.0f billion light years'%(d,np.sqrt(3*c**2/(8*np.pi*G*rhom*d))/ly/1e9))
for m,nm in ((1e-6,'1 milligram'),(Msun,'1 solar mass')): print('hole of %s: radius %.2e m; ball of cosmic matter with this mass: radius %.3g m = %.3g light years'%(nm,2*G*m/c**2,(3*m/4/np.pi/rhom)**(1/3),(3*m/4/np.pi/rhom)**(1/3)/ly))
print('matter in the part that we see: %.1e solar masses'%(4/3*np.pi*(46.5e9*ly)**3*rhom/Msun))
