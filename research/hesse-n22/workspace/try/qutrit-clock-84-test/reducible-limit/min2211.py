import numpy as np,sys,warnings
warnings.filterwarnings("ignore")
from coarse import *
from scipy.optimize import minimize_scalar
def lib(c,phi):
    s=np.sqrt(1-c*c); s2=np.sqrt(1-4*c*c)
    pts=[np.array([s,0,c]),np.array([-s,0,c]),np.array([s2*np.cos(phi),s2*np.sin(phi),-2*c]),np.array([-s2*np.cos(phi),-s2*np.sin(phi),-2*c])]
    def ray(v):
        th=np.arccos(v[2]); ph=np.arctan2(v[1],v[0]); return np.array([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph),0])
    d=[ray(v) for v in pts]; e3=np.array([0,0,1.+0j])
    R=np.array([e3]*3+[d[0]]*2+[d[1]]*2+[d[2],d[3]]); P=projs(R)
    L=[];names=[]
    for i,j in combinations(range(4),2):
        L.append(fine(clock_basis(P,0,[3,5,7,8][i],[3,5,7,8][j])[0])); names.append("pair%d%d"%(i,j))
    for i in range(4): L.append(coarse(d[i])); names.append("self%d"%i)
    for a in (0,1):
        for x in range(4):
            if x==a: continue
            H=(pr(d[x])-pr(d[a]))[:2,:2]; w,V=np.linalg.eigh(H); L.append(coarse(np.append(V[:,1],0))); names.append("uplus%d%d"%(a,x))
    L.append(coarse(e3)); names.append("axis")
    return P,L,names
f=lambda c: vis_pvm(lib(c,np.pi/2)[1],lib(c,np.pi/2)[0])
r=minimize_scalar(f,bounds=(0.25,0.35),method='bounded',options=dict(xatol=1e-10))
print("c*",r.x,"v*",r.fun, "qubit v'",3*r.fun/(r.fun+2))
P,L,names=lib(r.x,np.pi/2)
base=vis_pvm(L,P)
for k,nm in enumerate(names):
    v=vis_pvm(L[:k]+L[k+1:],P)
    if base-v>1e-9: print("needed",nm,round(base-v,6))
for dphi in (0.05,0.2): print("phi-",dphi,vis_pvm(lib(r.x,np.pi/2-dphi)[1],lib(r.x,np.pi/2-dphi)[0]))
