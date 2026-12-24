"""Checks of Theorem 2(a,b), Theorem 3 and Theorem 4 in random oceans (time step: implicit transport, then implicit gas exchange; the identities are exact for it)."""
import numpy as np
from chem import constants, state, solve_h, pco2, newton
rng=np.random.default_rng(11); res=[]; lin=[]; b4=[]; idn=[]; up=[]
for case in range(120):
    kind='DOR' if case%2 else 'OAE'; m,ns,N,steps,dt=6,3,3,60,.2; vol=rng.uniform(.3,3,m); X=rng.exponential(1,(m,m)); X=(X+X.T)/2; np.fill_diagonal(X,0); L=(np.diag(X.sum(0))-X)/vol[:,None]*10**rng.uniform(-2,.5); P=np.linalg.inv(np.eye(m)+dt*L)
    k=constants(rng.uniform(12,20)+rng.uniform(-2,2,ns),np.full(ns,35.)); A0=rng.uniform(2.2e-3,2.4e-3); pa=rng.uniform(300,600)*1e-6; ka=10**rng.uniform(-2.5,0,ns); Ce,_=newton(np.full(ns,pa*1e9),np.full(ns,A0),1e9,k,np.full(ns,1e-8)); C0=np.full(m,Ce.mean()); C0[:ns]=Ce
    src=np.zeros((N,m)); amp=10**rng.uniform(-6,-4.6); src[np.arange(N),rng.integers(0,ns,N)]=amp*rng.uniform(.3,1,N); al,ca=(src,0*src) if kind=='OAE' else (0*src,-src)
    n2=N+2; add=lambda z:np.vstack([np.zeros((1,m)),z,z.sum(0)[None]]); A=np.full((n2,m),A0); C=np.tile(C0,(n2,1)); H=np.full((n2,ns),1e-8); kn=[np.tile(z,(n2,1)) for z in k]; Y=np.zeros((N,m)); tot=0; Ab=0; mu=[0,9]; ok=True
    for t in range(steps):
        A=(A+dt*add(al))@P.T; C=(C+dt*add(ca))@P.T; Wst=C[1:-1].sum(0)-(N-1)*C[0]-C[-1]; Cn,H=newton(C[:,:ns]+dt*ka*pa,A[:,:ns],dt*ka,kn,H); C[:,:ns]=Cn
        s=state(H,A[:,:ns],kn); p=s['p']; zC,zA=C[1:-1].sum(0)-(N-1)*C[0],A[1:-1].sum(0)-(N-1)*A[0]; pz=pco2(zC[:ns],zA[:ns],k); Th=pz-p[0]-(p[1:-1]-p[0]).sum(0)
        W=C[1:-1].sum(0)-(N-1)*C[0]-C[-1]; idn.append(abs(W[:ns]-Wst[:ns]-dt*ka*(Th-(pz-p[-1]))).max()/amp); tot+=(dt*ka*vol[:ns]*Th).sum(); res.append(Th.min()/pa); up.append((tot-(W*vol).sum(),(W*vol).sum()))
        Y=(Y+dt*ca)@P.T; Y[:,:ns]=(Y[:,:ns]-dt*ka*s['pA'][0]*(A[1:-1,:ns]-A[0,:ns]))/(1+dt*ka*s['pC'][0]); lin.append((Y-(C[1:-1]-C[0])).min()/amp)
        Ab=max(Ab,(A[-1,:ns]-A0).max()); mu=[max(mu[0],s['pAA'].max()),min(mu[1],s['pC'].min())]
        if kind=='OAE': b4.append(((W*vol).sum(),.5*mu[0]/mu[1]*Ab*((A[-1]-A0)*vol).sum()))
b4=np.array(b4); up=np.array(up); bad=0
for n,c,t in (('Theorem 2(a): identity for the error',max(idn)<1e-7,'largest residual %.1e'%max(idn)),('Theorem 2(c,d): Theta >= 0',min(res)>-1e-13,'smallest %.1e'%min(res)),('Theorem 2(b): 0 <= over-count <= integral of kappa Theta',up.min()>-1e-15,'over-count is %.0f to %.0f %% of the bound'%tuple(np.percentile(up[:,1]/(up.sum(1)+1e-30),[1,99])*100)),('Theorem 3: linear response >= separate run in each cell',min(lin)>-1e-9,'smallest %.1e'%min(lin)),('Theorem 4: explicit bound',(b4[:,0]<=b4[:,1]+1e-18).all(),'over-count is at most %.0f %% of the bound'%(100*(b4[:,0]/b4[:,1]).max()))): print(('PASS ' if c else 'FAIL ')+n+': '+t); bad+=not c
print('test_bounds:','ALL PASS' if not bad else '%d FAIL'%bad)
