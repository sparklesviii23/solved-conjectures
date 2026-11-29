import numpy as np
from earth_motion import C_LIGHT, F_REF, SID, YEAR, velocities

def predictors(t):
    a=velocities(t,45)
    b=velocities(t,45,longitude=np.pi)
    k=F_REF/C_LIGHT**2
    z=k*(np.sum(a*a,axis=1)-np.sum(b*b,axis=1))/2
    rot=2*np.pi*t/SID
    x=np.column_stack((t*0+1,(t-t.mean())/YEAR,np.sin(rot),np.cos(rot)))
    q=z-x@np.linalg.lstsq(x,z,rcond=None)[0]
    return a,b,q
