"""Finite barycentric grids give upper estimates for simultaneous column fidelity."""
import numpy as np
from itertools import combinations
from functools import lru_cache
from atlas_frames import make_frame,ZONES,hesse_rows
def atlas():
    with open('indices.txt') as files:
        for record in files:
            zone,N,*excluded=record.split()
            skip=set(map(int,excluded))
            z=ZONES.index(zone)
            for i in range(int(N)):
                if i not in skip:
                    yield f'X{z:02}-{i:05}',zone,make_frame(zone,20261201+100000*z+i),None,None
q=np.sqrt((4+4*np.cos(np.pi/9))/9)
@lru_cache(None)
def grid(N,v):
    a,b,c=np.array([(i,j,N-i-j) for i in range(N//3+1) for j in range(i,(N-i)//2+1)]).T/N
    e2=a*b+b*c+a*c
    d=(1-v*v)/2
    z=e2>d
    return np.array([d*d-2*d*e2+2*a*b*c,-2*v*a*b*c,(a*b)**2,(a*c)**2,(b*c)**2])[:,z]
@lru_cache(None)
def comb(n):return np.array(list(combinations(range(n),3)))
def data(Y):
    R=Y/np.linalg.norm(Y,axis=1)[:,None]
    X=R[comb(len(R))]
    h=abs(X.conj()@X.transpose(0,2,1))**2
    return np.column_stack((np.ones(len(X)),abs(np.linalg.det(X)),np.sort(h[:,[0,1,2],[1,2,0]],axis=1)))
def score(Y,N=30,v=q):
    A=data(Y)
    return (A@grid(N,v)).max(axis=1).min()
def upper(Y,N=30):
    A=data(Y); lo,hi=.78,1.
    for _ in range(25):
        x=(lo+hi)/2
        if (A@grid(N,x)).max(axis=1).min()<0:lo=x
        else:hi=x
    return hi
if __name__=='__main__':
    print('Hesse',q,score(hesse_rows()),flush=True)
    records=[];bad=0;worst=-1
    for j,(fid,zone,Y,v,d) in enumerate(atlas()):
        z=score(Y,36)
        if z>0:bad+=1
        if z>worst:worst=z; print('new',j,fid,zone,z,upper(Y,60),flush=True)
        records.append((z,fid))
    print('atlas',j+1,'failed',bad,sorted(records)[-5:])
