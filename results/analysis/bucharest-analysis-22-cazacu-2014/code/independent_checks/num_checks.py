import numpy as np
rng=np.random.default_rng(0)
def Vf(x,A):
    s=0
    for i in range(len(A)):
        for j in range(i+1,len(A)):
            s+=np.sum((A[i]-A[j])**2)/(np.sum((x-A[i])**2)*np.sum((x-A[j])**2))
    return s
worst=0
for trial in range(300):
    N=rng.integers(3,6); n=rng.integers(3,7)
    A=rng.normal(size=(n,N))*rng.uniform(0.3,3)
    dd=[np.linalg.norm(A[i]-A[j]) for i in range(n) for j in range(i+1,n)]
    d=min(dd); D=max(dd)
    CV=4*(n-1)/d+(32/81)*(n-1)*(n-2)*D**2/d**3
    for k in range(50):
        i=rng.integers(n); u=rng.normal(size=N); u/=np.linalg.norm(u)
        rho=d/4*max(rng.uniform()**rng.uniform(1,6),1e-7)
        x=A[i]+rho*u
        ratio=abs(rho**2*Vf(x,A)-(n-1))/(CV*rho)
        worst=max(worst,ratio)
print("max |rho^2V-(n-1)|/(C_V rho) =",worst)
# Lemma A margin: -Δφ/φ - µω V >=0 on B_r, r<=r_*
worstA=np.inf
for trial in range(300):
    N=rng.integers(3,6); n=rng.integers(3,7)
    A=rng.normal(size=(n,N))
    dd=[np.linalg.norm(A[i]-A[j]) for i in range(n) for j in range(i+1,n)]
    d=min(dd); D=max(dd); lam=(N-2)**2/4; muw=lam/(n-1)
    CV=4*(n-1)/d+(32/81)*(n-1)*(n-2)*D**2/d**3; AV=(n-1)/(lam*CV); rs=min(d/4,AV/2)
    for k in range(50):
        i=rng.integers(n); u=rng.normal(size=N); u/=np.linalg.norm(u)
        rho=rs*max(rng.uniform()**rng.uniform(1,6),1e-7); x=A[i]+rho*u
        lhs=lam/rho**2+1/(rho*(AV-rho)); worstA=min(worstA,(lhs-muw*Vf(x,A))*rho**2)
print("min rho^2(-Δφ_i/φ_i - µω V) on B_r* =",worstA)
# tube disjointness: theta, eps=(r/2) sin(theta)*0.999 ; lateral point of tube1 at t just above h_eps, distance to ray2
r=1.0
for th in []:
    eps=0.999*(r/2)*np.sin(min(th,np.pi/2)); eps=min(eps,np.sqrt(3)/2*r)
    h=np.sqrt(r*r-eps*eps)
    e1=np.array([1.,0,0]); e2=np.array([np.cos(th),np.sin(th),0])
    best=np.inf
    for t in np.linspace(h,h+2*r,2001):
        for ang in np.linspace(0,2*np.pi,721):
            w=eps*(np.cos(ang)*np.array([0,1.,0])+np.sin(ang)*np.array([0,0,1.]))
            z=t*e1+w
            s=max(z@e2,0); dist=np.linalg.norm(z-s*e2)
            best=min(best,dist)
    print(f"theta={th:.3f} eps={eps:.4f} min dist(lateral bdry of tube1 outside ball, seg2)={best:.4f}  (<eps means NOT in dG)")
