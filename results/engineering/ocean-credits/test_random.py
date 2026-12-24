"""Random oceans: random positive conservative transport, temperature, gas exchange that varies in time, random projects.
Compares the sum of N separate runs with one combined run.  usage: test_random.py [cases] [seed]"""
import sys, numpy as np
from chem import constants, state, solve_h, newton
n=int(sys.argv[1]) if len(sys.argv)>1 else 150; rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
def run(kind,uniform):
    """returns min over cells and times of (sum of separate - combined)/scale, final relative over-count, and the largest C_i/A_i - m_minus at the surface"""
    m=int(rng.integers(3,9)); ns=int(rng.integers(1,m)); N=int(rng.integers(2,5)); steps=40; dt=rng.uniform(.05,.5)
    vol=rng.uniform(.2,3,m); X=rng.exponential(1,(m,m))*(rng.random((m,m))<.5)*10**rng.uniform(-2,1); np.fill_diagonal(X,0)
    for _ in range(300):                                                                  # balance the water flow: X_ij = flow from j to i
        X*=(X.sum(0)/np.maximum(X.sum(1),1e-30))[:,None]**.5; X*=(X.sum(1)/np.maximum(X.sum(0),1e-30))[None,:]**.5
    L=(np.diag(X.sum(0))-X)/vol[:,None]; P=np.linalg.inv(np.eye(m)+dt*L)
    T0=rng.uniform(-1.8,32); T=np.clip(T0+(rng.uniform(-2,2,ns) if uniform else rng.uniform(-30,30,ns)),-1.8,32); S=rng.uniform(32,37); k=[np.array(z*np.ones(ns)) for z in constants(T,S)]
    A0=np.full(m,rng.uniform(2.1e-3,2.45e-3)) if uniform else rng.uniform(2.1e-3,2.45e-3,m); pa=rng.uniform(300,700)*1e-6*np.linspace(1,rng.uniform(.8,1.5),steps)
    kk=10**rng.uniform(-4,0,ns); h=solve_h(1e-3,A0[:ns],k)*0+1e-8; Ce,_=newton(pa[0]*1e9,A0[:ns],1e9,k,h); C0=np.full(m,Ce.mean()); C0[:ns]=Ce*rng.uniform(.99,1.01,ns) if uniform else Ce*rng.uniform(.95,1.02,ns)
    amp=10**rng.uniform(-6,-4.3); a=np.zeros((N,m)); c=np.zeros((N,m))
    for i in range(N):
        s=rng.integers(0,ns); 
        if kind!='DOR' and (kind=='OAE' or rng.random()<.5): a[i,s]=amp*rng.uniform(.2,1)
        else: c[i,s]=-amp*rng.uniform(.2,1)
    on=rng.random((N,steps))<rng.uniform(.2,1)
    sa=np.vstack([np.zeros((1,m)),a,a.sum(0)[None]]); A=np.tile(A0,(N+2,1)); C=np.tile(C0,(N+2,1)); H=np.full((N+2,ns),1e-8); w=9; r=-9
    kn=[np.tile(z,(N+2,1)) for z in k]
    for t in range(steps):
        SA=np.vstack([np.zeros((1,m)),a*on[:,t:t+1],(a*on[:,t:t+1]).sum(0)[None]]); SC=np.vstack([np.zeros((1,m)),c*on[:,t:t+1],(c*on[:,t:t+1]).sum(0)[None]])
        A=(A+dt*SA)@P.T; C=(C+dt*SC)@P.T; g=kk*dt*(1+.8*np.sin(t))*3; Cn,H=newton(C[:,:ns]+g*pa[t],A[:,:ns],g,kn,H); C[:,:ns]=Cn
        W=C[1:-1].sum(0)-(N-1)*C[0]-C[-1]; w=min(w,W.min()/amp)
        dA,dC=A[1:-1]-A[0],C[1:-1]-C[0]; q=dA[:,:ns]>1e-12
        if q.any():
            mm=min(state(H[j],A[j,:ns],k)['mminus'].min() for j in (0,N+1)); r=max(r,(dC[:,:ns][q]/dA[:,:ns][q]).max()-mm)
    up=lambda j:((C[j]-C[0]-0*C0)*vol).sum()-0; return w,r,(W*vol).sum()/max(abs(((A[-1]-A[0])*vol).sum())+abs((c*on.sum(1)[:,None]*dt*vol).sum()),1e-30)
if __name__=='__main__':
    bad=0
    for kind,uni in (('DOR',False),('OAE',True),('mix',True),('OAE',False),('mix',False)):
        o=np.array([run(kind,uni) for _ in range(n)]); ok=o[:,1]<=0; neg=o[:,0]<-1e-9
        print('%-4s %-22s cases %d | condition holds in %d | negative there: %d | negative elsewhere: %d | over-count per unit added: median %.2e max %.2e min %.1e'%(kind,'similar surface waters' if uni else 'very different waters',n,ok.sum(),(neg&ok).sum(),(neg&~ok).sum(),np.median(o[:,2]),o[:,2].max(),o[:,2].min())); bad+=(neg&ok).sum()
    print('test_random:','ALL PASS' if not bad else 'FAIL')
