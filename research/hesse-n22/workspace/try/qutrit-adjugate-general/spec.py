import numpy as np
Q=np.linspace(0,1/3,201)
w=np.linspace(0,np.pi/6,61)
z=np.sqrt(2/3)*np.cos(w[:,None]+np.arange(3)[None,:]*2*np.pi/3)
d=np.concatenate([1/9+Q[:,None,None]*z[None,:,:]**2, 2/9+2*Q[:,None,None]*(z*np.roll(z,1,1))[None,:,:]],2)
L=1/54-2*Q/9+1.5*Q**2
u=np.maximum(L[:,None],np.linspace(0,.026,101)[None,:])
for c in np.arange(.13,.181,.005):
 s=(d*(d-c).clip(0)**2).sum(2).min(1)
 b=.375+22.5*u*u+9*(s[:,None]-(1/6+u-c)**2).clip(0)
 j,k=np.unravel_index(b.argmin(),b.shape)
 print(round(c,4),round(b.min(),8),round(Q[j],4),round(u[j,k],5))
