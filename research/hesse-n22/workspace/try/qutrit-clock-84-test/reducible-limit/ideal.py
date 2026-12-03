import numpy as np,sys
from core import *
from itertools import combinations
def ray(v):
    th=np.arccos(np.clip(v[2],-1,1)); ph=np.arctan2(v[1],v[0])
    return np.array([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph),0])
def F0(c,phi):
    s=np.sqrt(1-c*c); s2=np.sqrt(1-4*c*c)
    A=np.array([s,0,c]);B=np.array([-s,0,c]);C=np.array([s2*np.cos(phi),s2*np.sin(phi),-2*c]);D=np.array([-C[0],-C[1],-2*c])
    return [A,B,C,D]
def plane_basis(P,t):
    C=(P[t[0]]+W**2*P[t[1]]+W*P[t[2]])[:2,:2]
    u,s,vh=np.linalg.svd(C); U=u@vh
    ev,V=np.linalg.eig(U); Q,_=np.linalg.qr(V)
    B=np.zeros((3,3),complex);B[:2,:2]=Q;B[2,2]=1
    return B,abs(ev[0]-ev[1])
def fixed_lib(c,phi,triples=True):
    bl=F0(c,phi)
    d=[ray(v) for v in bl]  # A,B,C,D
    e3=np.array([0,0,1.])
    rays=np.array([e3,e3,e3,d[0],d[0],d[1],d[1],d[2],d[3]])
    P=projs(rays)
    idx=[3,5,7,8]
    lib=[]
    for i,j in combinations(idx,2):
        Q,s,g=clock_basis(P,0,i,j); lib.append(Q)
    if triples:
        for t in combinations(idx,3):
            lib.append(plane_basis(P,t)[0])
    return P,lib,rays
if __name__=="__main__":
    best=(9,)
    for c in np.linspace(0.02,0.49,24):
        row=[]
        for phi in np.linspace(0,np.pi/2,7):
            P,lib,_=fixed_lib(c,phi)
            v=vis(lib,P); P,lib2,_=fixed_lib(c,phi,False); v2=vis(lib2,P)
            row.append((v,v2)); best=min(best,(v,c,phi))
        print(round(c,3),' '.join(f"{a:.4f}/{b:.4f}" for a,b in row))
    print(best)
