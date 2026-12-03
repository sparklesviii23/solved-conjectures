"""Propose rational coefficients for the two-variable moment majorant."""
import numpy as np
from scipy.optimize import minimize_scalar

def optimal(v,m):
 R=3/(1-v)-2
 S=(1+np.sqrt(R)*m)**2/(9*m*(1+np.sqrt(R))**2)
 u=np.linspace(1e-9,1,12001)
 x=1-u**2;y=np.minimum(u*u,v*u)
 def val(B):
  C=max(0,np.max((1-u)/2-B*x/y))
  return B+C-3*B*S
 r=minimize_scalar(val,bounds=(0,.22),method='bounded')
 B=r.x
 return (2*(1-v)-v*m)/3-val(B),B,max(0,np.max((1-u)/2-B*x/y))
if __name__=='__main__':
 for v in [.71,.712,.715,.72,.725,.735,.75]:
  l=.1;h=.5
  for _ in range(28):
   m=(h+l)/2
   if optimal(v,m)[0]>0:l=m
   else:h=m
  print(v,l,optimal(v,l))
