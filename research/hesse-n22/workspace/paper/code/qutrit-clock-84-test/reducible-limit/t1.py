import numpy as np,sys
from core import *
# Hesse test
w=W
fid=np.array([0,1,-1])/np.sqrt(2)
Xs=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,w,w*w])
rays=np.array([np.linalg.matrix_power(Xs,a)@np.linalg.matrix_power(Z,b)@fid for a in range(3) for b in range(3)])
print(full_vis(rays,info=True), (1+4*np.cos(np.pi/9))/6)
