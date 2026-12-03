"""Diagnostic bounded-family search. The selected integer parameters allow exact replay."""
from pathlib import Path
import sys,math,random
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'moments'),str(HERE.parents[1]/'qutrit-075/verify_qutrit_075.pyz')]
from shared_tuple import family
from pairs import polynomials
from fractions import Fraction as F
v=.715;b=(1-.81649)/2;alpha=(1-v)/3
w,same,bx,by,U,V=polynomials(F('.715'))
rng=random.Random(239)
best=10
for iteration in range(8000):
    flux=[rng.randrange(10,91) for _ in range(3)]
    ee=[rng.randrange(20,51) for _ in range(3)]
    m=rng.randrange(61,66)
    c,x,p,s=map(np.array,family([q/100 for q in flux],[q/100 for q in ee for i in range(3)],m/100))
    if min(c)>437/1500 and max(c)<563/1500:continue
    a=s[:,None]*p
    gain=np.sqrt((1-x)*(a+a.T)**2+x*(a-a.T)**2)
    pair=alpha*s+(.5*(alpha*(1-x)*s[None,:]-(a+a.T-gain)/2))@c+((alpha-.5)*s+.5*a.T).max(axis=1)
    sw=(alpha-b)*(1-x)*(s[:,None]-s[None,:])-.81649*a+((1-b)*x-b)*a.T
    plant=alpha*s+((alpha-b)*(1-x)*s[None,:]+(b-(1-b)*x)*a.T+np.maximum(0,sw))@c
    val=max(pair.max(),plant.max())
    if val<best:
        best=val
        print(flux,ee,m,val,flush=True)
