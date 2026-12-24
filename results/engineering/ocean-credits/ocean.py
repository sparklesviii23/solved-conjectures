"""Idealised global ocean (one closed basin with the area of the world ocean, 10 x 5 degrees, 12 levels), steady circulation, upwind transport.
Separate runs for N coastal projects, one combined run, and linear (small-pulse) responses.  Theta of PROOF.md, formula (7), is tested at each step.
usage: ocean.py total_rate_GtCO2_per_year [sites] [mode OAE|DOR] [pa_end] [share]     (share: runs without one project in place of the linear responses)"""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from chem import constants, state, newton, pco2
nx,ny,dz=36,30,np.array([50,50,100,100,200,300,400,500,600,800,900,1000.]); nz=len(dz); RHO=1025; Sv=1e6*3.156e7
yc=np.linspace(-72.5,72.5,ny); ye=np.linspace(-75,75,ny+1); dy=5*111e3; area=np.outer(np.cos(np.radians(yc)),np.ones(nx)); area*=3.6e14/area.sum(); dxc=area/dy; I=lambda k,j,i:(k*ny+j)*nx+i; n=nx*ny*nz
vol=(dz[:,None,None]*area[None]).ravel(); T=np.clip(-1.5+30*np.cos(np.radians(yc))**2.2,-1.8,29)[:,None]*np.ones(nx)
def transport():
    F={}                                                                                   # exchange flow (m3/yr) from cell b into cell a
    def add(a,b,q): F[(a,b)]=F.get((a,b),0)+q
    def flow(a,b,q): add(b,a,q) if q>0 else add(a,b,-q)                                      # q from a to b
    xs=np.linspace(0,1,nx+1); psi=np.zeros((ny+1,nx+1))
    for j in range(ny+1):
        y=ye[j]; amp=40*np.sin(np.pi*np.clip(abs(y),0,75)/37.5)*np.sign(y)*-1
        psi[j]=amp*(1-xs)*(1-np.exp(-xs/.06))
    psi[0]=psi[-1]=0; wz=np.where(np.cumsum(dz)<=800,dz,0); wz=wz/wz.sum()
    ze=np.concatenate([[0],np.cumsum(dz)]); Phi=np.zeros((ny+1,nz+1))                        # meridional overturning: northward flow above level z
    for j in range(1,ny):
        for k in range(1,nz):
            y,z=ye[j],ze[k]; deep=18*np.clip((y+65)/15,0,1)*np.clip((70-y)/8,0,1)*(np.clip(z/800,0,1) if z<800 else np.clip((5000-z)/2700,0,1))
            sh=25*np.sin(np.pi*np.clip(abs(y),0,35)/35)*np.sign(y)*(z/50 if z<=50 else np.clip((400-z)/350,0,1)); Phi[j,k]=deep+sh
    for k in range(nz):
        for j in range(ny):
            for i in range(nx):
                if i+1<nx: flow(I(k,j,i),I(k,j,i+1),(psi[j,i+1]-psi[j+1,i+1])*wz[k]*Sv)
                if j+1<ny: flow(I(k,j,i),I(k,j+1,i),((psi[j+1,i+1]-psi[j+1,i])*wz[k]+(Phi[j+1,k+1]-Phi[j+1,k])/nx)*Sv)
                if k+1<nz: flow(I(k,j,i),I(k+1,j,i),-(Phi[j+1,k+1]-Phi[j,k+1])/nx*Sv)
                y=abs(yc[j])
                if i+1<nx: q=1000*3.156e7*dy*dz[k]/dxc[j,i]; add(I(k,j,i),I(k,j,i+1),q); add(I(k,j,i+1),I(k,j,i),q)
                if j+1<ny: q=1000*3.156e7*.5*(dxc[j,i]+dxc[j+1,i])*dz[k]/dy; add(I(k,j,i),I(k,j+1,i),q); add(I(k,j+1,i),I(k,j,i),q)
                if k+1<nz:
                    z=ze[k+1]; Kv=1e-2 if z<=(400 if y>50 else 200 if y>35 else 50) else 3e-5+1e-4*(z>2000); q=Kv*3.156e7*area[j,i]*2/(dz[k]+dz[k+1]); add(I(k,j,i),I(k+1,j,i),q); add(I(k+1,j,i),I(k,j,i),q)
    a,b=np.array(list(F)).T; q=np.array(list(F.values())); inn=np.bincount(a,q,n); out=np.bincount(b,q,n)
    return (sp.diags(out/vol)-sp.csr_matrix((q/vol[a],(a,b)),shape=(n,n))).tocsc(),abs(inn-out).max()/Sv
def setup():
    L,res=transport(); ns=nx*ny; k=[np.broadcast_to(z,ns).copy() for z in constants(T.ravel(),35.)]
    kw=(.12+.10*np.abs(np.sin(np.radians(yc)))**1)[:,None]*np.ones(nx)*8766; ice=np.where(abs(yc)>68,.3,1.)[:,None]
    kap=(kw*ice).ravel()*k[0]/dz[0]                                                        # kg/m3 cancels: dC/dt = kap (pa-p) in mol/kg/yr
    B=np.zeros(n); e=1e15*9/12*(area/area.sum()).ravel(); B[:ns]-=e; z=np.cumsum(dz); fr=np.where(z>100,np.exp(-(z-dz)/700)-np.exp(-z/700),0); fr/=fr.sum()
    for q in range(nz): B[q*ns:(q+1)*ns]+=fr[q]*e
    return L,res,k,kap,B/(vol*RHO),ns
def spinup(L,k,kap,B,ns,A0):
    C=np.full(n,2.05e-3); h=np.full(ns,1e-8)                                                # steady state at 280 uatm by Newton, then 1850-2025
    from chem import solve_h
    for it in range(12):
        h=solve_h(C[:ns],np.full(ns,A0),k); s=state(h,A0,k); r=-(L@C)+B; r[:ns]+=kap*(280e-6-s['p']); J=L+sp.diags(np.concatenate([kap*s['pC'],np.zeros(n-ns)])); d=sl.splu(J.tocsc()).solve(r); C=C+np.clip(d,-1e-4,1e-4)
        if abs(d).max()<1e-13: break
    dt=.5; lu=sl.splu((sp.eye(n)+dt*L).tocsc()); H=h
    for t in range(350): C=lu.solve(C+dt*B); C[:ns],H=newton(C[:ns]+dt*kap*(280+145*((t+1)/350)**3)*1e-6,np.full(ns,A0),dt*kap,k,H)
    return C,H
def sites(N):
    js=np.linspace(4,ny-4,(N+1)//2).astype(int); return [(j,i) for j in js for i in (0,nx-1)][:N]
def main(rate,N,mode,paend,share=False,years=50,dt=.1):
    L,res,k,kap,B,ns=setup(); A0=2.3e-3; C,H=spinup(L,k,kap,B,ns,A0); lu=sl.splu((sp.eye(n)+dt*L).tocsc()); M=vol*RHO; pt=sites(N); mol=rate*1e15/44/.84/N; eps=1e-4
    cols=2*N+2; src=np.zeros((n,cols))                                                       # 0 baseline, 1..N separate, N+1 combined, then N linear responses
    for i,(j,x) in enumerate(pt): c=I(0,j,x); src[c,1+i]=mol/M[c]; src[c,N+1]+=mol/M[c]; src[c,N+2+i]=eps*mol/M[c]
    if share: src[:,N+2:]=src[:,[N+1]]-src[:,1:N+1]; eps=1.
    sg=1 if mode=='OAE' else 0; A=np.full((n,cols),A0); C=np.tile(C[:,None],cols); H=np.tile(H,(cols,1)); kn=[np.tile(z,(cols,1)) for z in k]; out=[]; c5=[]; wmin=9; th=9
    for t in range(int(round(years/dt))):
        pa=(425+(paend-425)*(t+1)*dt/years)*1e-6
        if sg: A=lu.solve(A+dt*src)
        C=lu.solve(C+dt*B[:,None]-(0 if sg else dt)*src); Cn,H=newton(C[:ns].T+dt*kap*pa,A[:ns].T,dt*kap,kn,H); C[:ns]=Cn.T; h=H[:N+1]; p=state(h,A[:ns,:N+1].T,[z[:N+1] for z in kn])['p']
        ps=pco2(C[:ns,1:N+1].sum(1)-(N-1)*C[:ns,0],A[:ns,1:N+1].sum(1)-(N-1)*A[:ns,0],k); th=min(th,(ps-p[0]-(p[1:]-p[0]).sum(0)).min()*1e6)
        if (t+1)%50==0:
            U=((C-C[:,:1])*M[:,None]).sum(0)+(0 if sg else 1)*(src*M[:,None]).sum(0)*(t+1)*dt; W=C[:,1:N+1].sum(1)-(N-1)*C[:,0]-C[:,N+1]; wmin=min(wmin,W.min()); y=(t+1)*dt
            if share: f=U[1:N+1]; l=U[N+1]-U[N+2:]; print('  year %2d: sum of last-in %.4f <= all %.4f <= sum of separate %.4f Gt; last-in <= separate for each project: %s'%(y,l.sum()*44e-15,U[N+1]*44e-15,f.sum()*44e-15,bool((l<=f).all())))
            if sg:                                                                          # condition (5) with m at the state of the combined run
                q=A[:ns,1:N+1]-A0; m=state(H[N+1],A[:ns,N+1],k)['mminus']; x=np.where(q>1e-10,(C[:ns,1:N+1]-C[:ns,:1])/np.where(q>1e-10,q,1)-m[:,None],-9).max(1); c5.append((y,x.max(),(x>0).sum()))
            out.append((y,U[N+1]*44e-15,U[N+1]/(mol*N*y),(U[1:N+1].sum()/U[N+1]-1)*100,(U[N+2:].sum()/eps/U[N+1]-1)*100,(A[:ns,N+1]-A0).max()*1e6,(A[:ns,N+1]-A0).mean()*1e6))
    if share: print('  %s smallest Theta %.1e uatm'%('PASS' if th>-1e-6 else 'FAIL',th)); return out
    print('%s %.1f Gt/yr, %d sites, pCO2 at end %d; water balance %.0e Sv'%(mode,rate,N,paend,res)); print('  year  uptake Gt  efficiency  over-count % (separate runs)  over-count % (linear)  max dA  mean dA umol/kg')
    for o in out:
        if o[0] in (5,10,20,30,50): print('  %4d %9.2f %9.3f %16.3f %22.3f %14.1f %8.2f'%o)
    if c5: print('  largest C_i/A_i - m, m at the combined state (cells above 0 of %d): '%ns+', '.join('year %d: %+.3f (%d)'%z for z in c5 if z[0] in (5,20,30,50)))
    print('  %s smallest Theta at any surface cell and step %.1e uatm; smallest over-count in any cell %.1e mol/kg'%('PASS' if th>-1e-6 and wmin>-1e-14 else 'FAIL',th,wmin)); return out
if __name__=='__main__': a=sys.argv; main(float(a[1]),int(a[2]) if len(a)>2 else 20,a[3] if len(a)>3 else 'OAE',float(a[4]) if len(a)>4 else 550,len(a)>5)
