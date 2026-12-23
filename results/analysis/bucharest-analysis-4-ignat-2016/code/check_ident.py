import numpy as np
L=40.; N=2**14; dx=2*L/N; x=-L+np.arange(N)*dx; xs=(np.arange(N)-N//2)*dx
F=lambda ker: np.fft.fft(np.fft.ifftshift(ker))*dx
c=lambda kh,u: np.real(np.fft.ifft(kh*np.fft.fft(u)))
kk=2*np.pi*np.fft.fftfreq(N,dx); d=lambda u: np.real(np.fft.ifft(1j*kk*np.fft.fft(u)))
kap=1.0
K=.5*np.exp(-abs(xs)); G=kap*np.sign(xs)*np.exp(-2*abs(xs)); H=kap*.5*np.exp(-2*abs(xs))
Kh,Gh,Hh=F(K),F(G),F(H)
u=0.2*np.exp(-x**2/4)*np.sin(2*x)+0.1*np.exp(-(x-3)**2)
N_=lambda u: c(Kh,u)-u+.25*c(Gh,u*u)+.5*c(Gh,u)*u
v=d(u); vt=d(N_(u))
Pv=c(Kh,v)+.5*u*c(Gh,v)+.5*c(Gh,u*v); Pint=1+.5*c(Gh,u)
print('Pint vs 1+G*u/2 sanity: int G =',np.sum(G)*dx)
r1=vt-(Pv-Pint*v+c(Gh,u)*v); r2=c(Gh,u)+c(Hh,v)
print('identity (V) resid',np.max(abs(r1)),'max|vt|',np.max(abs(vt)),' IBP resid',np.max(abs(r2)))
# brute-force direct quadrature check of P form at a few points
i=np.searchsorted(x,[-1.3,0.4,2.7])
for j in i:
    Pxy=.5*np.exp(-abs(x[j]-x))+.5*kap*np.sign(x[j]-x)*np.exp(-2*abs(x[j]-x))*(u[j]+u)
    lhs=np.sum(Pxy*(v-v[j]))*dx+c(Gh,u)[j]*v[j]
    print('pt',x[j],'direct',lhs,'vt',vt[j])
