import numpy as np
L=60.; N=2**13; dx=2*L/N; x=-L+np.arange(N)*dx; xs=(np.arange(N)-N//2)*dx
def F(ker): return np.fft.fft(np.fft.ifftshift(ker))*dx
c=lambda kh,u: np.real(np.fft.ifft(kh*np.fft.fft(u)))
kk=2*np.pi*np.fft.fftfreq(N,dx)
d=lambda u: np.real(np.fft.ifft(1j*kk*np.fft.fft(u)))
def kernels(name,kap):
    if name=='exp':   # K=e^{-|x|}/2, G=kap sgn e^{-2|x|}  (not -kap K')
        K=.5*np.exp(-abs(xs)); G=kap*np.sign(xs)*np.exp(-2*abs(xs))
        CGK=2*kap; CHK=kap; B=kap/2; G1=kap
    if name=='sech':  # K=sech/pi, G=-kap K'
        K=1/np.cosh(xs)/np.pi; G=kap*np.tanh(xs)/np.cosh(xs)/np.pi
        CGK=kap; CHK=kap; B=kap; G1=2*kap/np.pi
    H=np.array([np.sum(G[(xs>=abs(z))])*dx for z in xs]) if False else None
    return F(K),F(G),K,G,CGK,CHK,B,G1
def checkH(name,kap):
    Kh,Gh,K,G,CGK,CHK,B,G1=kernels(name,kap)
    Gp=np.where(xs>0,G,0); Hp=np.cumsum(Gp[::-1])[::-1]*dx
    H=np.where(xs>=0,Hp,Hp[::-1][(np.arange(N)) % N]) # crude, check only x>=0
    pos=xs>=0
    print(name,'B num',np.sum(xs*G)*dx,'B',B,'G1',np.sum(abs(G))*dx,G1,
          'max |G|/K',np.max(abs(G)/K),'max H/K (x>=0)',np.max(Hp[pos]/K[pos]),'CHK',CHK)
def run(name,kap,phi,T=40,dt=0.02,tag=''):
    Kh,Gh,K,G,CGK,CHK,B,G1=kernels(name,kap)
    m=np.max(abs(phi)); assert m<1/CGK
    gam=(1-CGK*m)/CHK; g=G1*m; mu=gam-g/B
    rhs=lambda u: c(Kh,u)-u+.25*c(Gh,u*u)+.5*c(Gh,u)*u
    u=phi.copy(); M0=np.max(d(u))
    Ts=np.log(max(M0/mu,1))/(B*mu) if mu>0 else np.nan
    def psi(t):
        if mu<=0: return np.nan
        if M0<=mu: return M0/(1+B*M0*t)
        return M0*np.exp(-B*mu*t) if t<=Ts else mu/(1+B*mu*(t-Ts))
    worst_i=-1e9; worst_ii=-1e9; n=int(T/dt)
    for k in range(n+1):
        t=k*dt; M=np.max(d(u))
        if M0<=gam: worst_i=max(worst_i,M-M0/(1+B*M0*t))
        if mu>0: worst_ii=max(worst_ii,M-psi(t))
        k1=rhs(u);k2=rhs(u+.5*dt*k1);k3=rhs(u+.5*dt*k2);k4=rhs(u+dt*k3);u=u+dt/6*(k1+2*k2+2*k3+k4)
    print(f"{name} kap={kap} {tag} m={m:.3f} M0={M0:.3f} gam={gam:.3f} mu={mu:.3f} "
          f"max(M-bound_i)={worst_i if M0<=gam else 'n/a'} max(M-psi)={worst_ii if mu>0 else 'n/a'} t*M(T)={T*np.max(d(u)):.3f} 1/B={1/B:.3f}")
checkH('exp',1.0); checkH('sech',1.0)
# (i): data with Lip+ just below gamma, sign-changing
for name,kap in [('exp',1.0),('sech',1.0)]:
    for m in [0.1,0.2]:
        Kh,Gh,K,G,CGK,CHK,B,G1=kernels(name,kap); gam=(1-CGK*m)/CHK
        # tanh ramp from -m to m with slope gam*0.99 at center, then smooth return
        w=2*m/(gam*0.99*2)  # slope of m*tanh(x/w)= m/w
        w=m/(0.99*gam)
        phi=m*np.tanh((x+10)/w)*np.exp(-((x+10)/30)**8)
        phi=phi - 0  # mean not zero fine
        run(name,kap,phi,tag='(i) signchg ramp')
        phi2=m*np.exp(-(x/(m/(0.99*gam)*1.1658))**2)  # max slope of m e^{-(x/s)^2} = m*sqrt(2/e)/s
        run(name,kap,phi2,tag='(i) gauss')
    # (ii) steep ramps
    m=0.1 if name=='exp' else 0.2
    for wdt in [0.3,0.05]:
        phi=m*np.tanh(x/wdt)*np.exp(-(x/20)**8)
        run(name,kap,phi,tag=f'(ii) ramp w={wdt}')
