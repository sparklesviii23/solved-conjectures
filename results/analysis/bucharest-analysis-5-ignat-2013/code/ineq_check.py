# Random discrete checks of Lemma 1, Lemma 4/5 (Nash), Lemma 6 (Stroock-Varopoulos) on a periodic 1D grid.
import numpy as np
rng=np.random.default_rng(1)
n,dx=512,0.1
x=(np.arange(n)-n//2)*dx
def kern(f):
    k=f(x); k=np.maximum(k,0); k/= k.sum()*dx; return k
J=kern(lambda s: np.where(np.abs(s)<=1, np.abs(s+1e-9)**-0.5,0.))
G=kern(lambda s: np.where((s>=0)&(s<=2),1.,0.)*(1+3*rng.random(n)))  # non-symmetric rough G
Jh=np.fft.fft(np.fft.ifftshift(J))*dx; Gh=np.fft.fft(np.fft.ifftshift(G))*dx
conv=lambda kh,v: np.real(np.fft.ifft(kh*np.fft.fft(v)))
worst1=-1e9; worst6=-1e9
for trial in range(3000):
    u=rng.standard_normal(n)*rng.random(n)**rng.integers(1,6)*10**rng.uniform(-2,2)
    q=rng.uniform(1,6); r=rng.uniform(1.01,12); p=rng.uniform(1,8)
    f=np.abs(u)**(q-1)*u
    g=np.abs(u)**(r-2)*u
    L1=np.sum(g*(conv(Gh,f)-f))*dx/ (np.sum(np.abs(u)**(r-1+q))*dx)
    worst1=max(worst1,L1)
    g2=np.abs(u)**(2*p-2)*u; v=np.abs(u)**p
    lin=2*p*np.sum(g2*(conv(Jh,u)-u))*dx
    E=np.sum(v*v)*dx-np.sum(v*conv(Jh,v))*dx   # = 1/2 sum sum J (v(x)-v(y))^2
    worst6=max(worst6,(lin+2*E)/max(E,1e-300))
print("Lemma1 max normalized LHS (should be <=0):",worst1)
print("Lemma6 max (lin+2E)/E (should be <=0):",worst6)
# symbol bound for this discrete J
xi=2*np.pi*np.fft.fftfreq(n,dx)
s=1-np.real(Jh)
m=np.minimum(xi**2,1); mask=xi!=0
print("min (1-Jhat)/min(xi^2,1):",np.min(s[mask]/m[mask]))
