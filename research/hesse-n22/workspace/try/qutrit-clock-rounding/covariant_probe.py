"""Finite diagnostic of the contrast-polar rule on covariant Hesse costs."""
from itertools import product
import numpy as np
from test_clock import OMEGA,trial

def sampling():
    z=np.diag(OMEGA**np.arange(3))
    shift=np.roll(np.eye(3),1,axis=0)
    wh=[np.linalg.matrix_power(shift,i)@np.linalg.matrix_power(z,j)
        for i,j in product(range(3), repeat=2)]
    plane=np.array([[1,0],[0,1/np.sqrt(2)],[0,1/np.sqrt(2)]])
    for k in range(4):
        for l in range(3):
            for h in (0,.45,.9,1):
                c=(k+.5)/4
                d=np.sqrt(c*(1-c))*np.exp(2j*np.pi*l/3)
                base=plane@((1-h)*np.eye(2)/2+h*np.array([[c,d],[d.conjugate(),1-c]]))@plane.T
                costs=np.array([m@base@m.conj().T for m in wh])
                yield (*trial(costs),k,l,h)

if __name__=='__main__':
    data=list(sampling())
    print('48 covariant fixtures: lowest diagnostic',min(data,key=lambda x:x[0]))
