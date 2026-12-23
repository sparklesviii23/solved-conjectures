import numpy as np
L=40.; N=2**13; dx=2*L/N; x=-L+(np.arange(N)+.5)*dx; xs=(np.arange(N)-N//2)*dx
k=1.0
K=.5*np.exp(-abs(xs)); G=.5*k*np.sign(xs)*np.exp(-abs(xs)); H=k*K
f=lambda ker: np.fft.fft(np.fft.ifftshift(ker))*dx
Kh,Gh,Hh=f(K),f(G),f(H); Kh/=Kh[0].real
c=lambda kh,u: np.real(np.fft.ifft(kh*np.fft.fft(u)))
d=lambda u: np.real(np.fft.ifft(1j*2*np.pi*np.fft.fftfreq(N,dx)*np.fft.fft(u)))
u=0.4*np.exp(-x**2)*(1+0.3*np.sin(3*x))
N_=lambda u: c(Kh,u)-u+.25*c(Gh,u*u)+.5*c(Gh,u)*u
v=d(u)
lhs=d(N_(u))       # v_t
# formula: int P (v(y)-v(x)) dy - (H*v) v
Pv=c(Kh,v)+.5*u*c(Gh,v)+.5*c(Gh,u*v); Pint=1+.5*c(Gh,u)
rhs=Pv-Pint*v-c(Hh,v)*v
print("max|vt - formula| =",np.max(abs(lhs-rhs)),"  max|vt|=",np.max(abs(lhs)))
print("G*u vs -H*v:",np.max(abs(c(Gh,u)+c(Hh,v))))
