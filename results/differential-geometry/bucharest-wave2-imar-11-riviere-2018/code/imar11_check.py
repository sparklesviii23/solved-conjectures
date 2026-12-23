import numpy as np, itertools, math
M,lam,K=3,0.3,4
N=M*M; rho=lam*lam
# stage-K points of E (digits then zeros): position = sum_k lam^{k-1}/M * (i,j)
pts=[];vals=[]
for digs in itertools.product(range(N),repeat=K):
    x=np.zeros(2); v=0.0
    for k,a in enumerate(digs,1):
        i,j=divmod(a,M); x+=lam**(k-1)/M*np.array([i,j]); v+=a*rho**k
    pts.append(x); vals.append(v)
P=np.array(pts); V=np.array(vals)
C=N*rho/((1-rho)*(1/M-lam)**2)
worst=0.0; mingap=1e9
for s in range(0,len(P),500):
    d2=((P[s:s+500,None,:]-P[None,:,:])**2).sum(-1)
    dv=np.abs(V[s:s+500,None]-V[None,:])
    m=d2>0
    worst=max(worst,(dv[m]/d2[m]).max())
sv=np.sort(V); mingap=np.diff(sv).min()
print("points",len(P),"Holder ratio max",worst,"claimed C",C)
print("min value gap",mingap,"rho^K*(1-(N-1)rho/(1-rho))",rho**K*(1-(N-1)*rho/(1-rho)))
# hull-vertex/maximizing condition with v_p = r_p phi(T*p), r_p = R - eps*f(p)
R,T=1.0,0.2
for eps in [1e-3,2e-4,1e-4]:
    lt=T*P; phi=np.stack([np.cos(lt[:,0])*np.cos(lt[:,1]),np.cos(lt[:,0])*np.sin(lt[:,1]),np.sin(lt[:,0])],1)
    r=R-eps*V; Vv=r[:,None]*phi
    bad=0
    for s in range(0,len(P),500):
        g=(Vv[s:s+500]**2).sum(1)[:,None]-Vv[s:s+500]@Vv.T
        idx=np.arange(s,min(s+500,len(P)))
        g[np.arange(len(idx)),idx]=1
        bad+=(g<=0).sum()
    print("eps",eps,"violations of <v_p,v_p-v_q> > 0:",bad)
print("dim formula log M/log(1/lam)",math.log(M)/math.log(1/lam), " log10/log11",math.log(10)/math.log(11))
