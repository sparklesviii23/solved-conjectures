"""Tests for Propositions 3 and 4 and Lemma 7 of PROOF.md, section 8 (sections as in logs.py)."""
import numpy as np, logs
ok=lambda n,c,t='': print(('PASS ' if c else 'FAIL ')+n+(' '+t if t else ''))
bad=0
def check(n,c,t=''):
    global bad; bad+=not c; ok(n,c,t)
def changes(f,tol=0): s=np.sign(f[abs(f)>tol]); return int((s!=np.roll(s,1)).sum())
D=lambda y:np.fft.ifft(1j*np.fft.fftfreq(len(y),1/len(y))*np.fft.fft(y)).real
rng=np.random.default_rng(3)
# Proposition 3: symmetry under a rotation by 2 pi/k
low=[]
for k in (2,3,4,5):
    for s in range(3):
        K=logs.random_section(100*k+s,8,.8); keep=(K.n%k==0); K=logs.Section(K.A*keep,K.B*keep)
        if K.curvature(np.linspace(0,2*np.pi,2000)).min()<=0: K=logs.Section(K.A*.3,K.B*.3)
        for rho in (.08,.23,.41):
            W=logs.waterlines(K,rho,512); low.append(changes(W['dV'],1e-13)-2*k)
check('Proposition 3: at least 2k equilibria for k-fold symmetry',min(low)>=0,'%d cases'%len(low))
# Proposition 4: densities near one half
worst=9; wid=[]
for s in range(12):
    K=logs.random_section(500+s,6,.95); H=logs.waterlines(K,.5,512); Om=np.ptp(H['V'])
    f=np.linspace(0,2*np.pi,4000); R=abs(K.r(f)*np.exp(1j*f)-K.G).max(); d=Om/(2*K.area*R); wid.append(d)
    for t in (.3,.7,.99): W=logs.waterlines(K,.5-t*d,512); worst=min(worst,changes(W['dV'],1e-13)); assert abs(W['V']-H['V']).max()<=t*d*K.area*R*(1+1e-9)
check('Proposition 4: at least four equilibria for |rho-1/2| < Omega/(2|K|R)',worst>=4,'half widths %.1e to %.1e'%(min(wid),max(wid)))
# Lemma 7: the weight of a line that crosses the section has two sign changes; exact law with the pole
cnt=[]; law=[]; sg=[]; out=[]
for s in range(10):
    K=logs.random_section(900+s,7,.9)
    for rho in (.06,.2,.35,.46):
        W=logs.waterlines(K,rho,1024); v,w,m,mu,l,dl=[W[k] for k in ('v','w','m','mu','l','dl')]; pole=mu*m-l*dl*w+l*l*v; dt=2*np.pi/1024
        law.append(abs((W['dV']*pole).sum()-.4*(l**5*w).sum())*dt/(abs(W['dV'])*abs(pole)).sum()/dt)
        f=np.linspace(0,2*np.pi,2000); B=K.r(f)*np.exp(1j*f)-K.G
        for _ in range(12):
            c=np.exp(2j*np.pi*rng.random()); h=(B*np.conj(c)).real; be=rng.uniform(h.min()+.02,h.max()-.02); cnt.append(changes((pole*np.conj(c)).real-be*mu))
            out.append(changes((pole*np.conj(c)).real-3*mu*abs(h).max()))
check('Lemma 7: exactly two sign changes for lines through the section',set(cnt)=={2},'%d lines'%len(cnt))
check('Lemma 7: exact law with the pole',max(law)<1e-9,'largest relative residual %.1e'%max(law))
check('control: lines outside the section can give more sign changes',max(out)>2,'up to %d'%max(out))
# wet arc formula V' = int_arc (x.v-s) d(|x|^2/2)
e=[]
for s in range(6):
    K=logs.random_section(40+s,6,.9); W=logs.waterlines(K,.27,64); x,g=np.polynomial.legendre.leggauss(200)
    for j in range(0,64,7):
        th=W['th'][j]; p,q=W['m'][j]-W['l'][j]*W['w'][j]+K.G,W['m'][j]+W['l'][j]*W['w'][j]+K.G; a,b=np.angle(p),np.angle(q); b+=2*np.pi*(b<a); f=(a+b)/2+(b-a)/2*x
        X=K.r(f)*np.exp(1j*f)-K.G; dX=(K.dr(f)+1j*K.r(f))*np.exp(1j*f); hh=(X*np.exp(-1j*th)).real-(W['m'][j]*np.exp(-1j*th)).real; e.append(abs((hh*(X*np.conj(dX)).real*g).sum()*(b-a)/2-W['dV'][j]))
check('formula (36): the moment is a positive mean of the slope of |x|^2/2 on the wet arc',max(e)<1e-10,'largest error %.1e'%max(e))
print('test_logs2: '+('ALL PASS' if not bad else '%d FAIL'%bad))
