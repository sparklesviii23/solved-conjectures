"""Earth velocity fixture used by this synthetic receiver experiment."""
import numpy as np

C_LIGHT = 299792.458
F_REF = 100e6
SID = 0.9972695663
YEAR = 365.256
TILT = np.deg2rad(23.44)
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

