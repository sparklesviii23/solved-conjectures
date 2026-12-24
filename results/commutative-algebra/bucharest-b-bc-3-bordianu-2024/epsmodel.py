# Model of the oscillatory correction eps(n) = q*(n) - (c0 n + c1): with rho_k e^{i psi_k} = oscillating/main term
# at q0 = c0 n + c1 (saddle formulas), eps(n) ~ min_k [ -log rho_k - log(-cos psi_k) ] / F_c.
import sys
from saddle import *
mp.mp.dps=30
P={'I':('ideal',mp.mpf('0.784240817821717608645460823553'),mp.mpf('-0.94130650202226981158'),mp.mpf('0.23955420416242905567')),
   'J':('ideal',mp.mpf('0.784240817821717608645460823553'),mp.mpf('-1.0959342901129023167'),mp.mpf('0.23955420416242905567')),
   'SI':('quot',mp.mpf('0.438198676101709063907092748502'),mp.mpf('-0.63649498391646594071'),mp.mpf('0.16473084926345461974')),
   'SJ':('quot',mp.mpf('0.438198676101709063907092748502'),mp.mpf('-0.99485445565710793605'),mp.mpf('0.16473084926345461974'))}
FC={'ideal':mp.mpf('0.9126308697426'),'quot':mp.mpf('1.49842411331483')}
def eps_model(mod,n):
    mode,c0,c1,ks=P[mod]; G=g if mod in ('J','SJ') else (lambda w:1)
    q=c0*n+c1; c=q/n; best=None
    W=int(2.5*mp.sqrt(n))
    for k in range(max(int(ks*n)-W, int(0.13*n)+1 if mode=="quot" else 2),int(ks*n)+W+1):   # quotients: stay above the Stokes line kappa_S = 0.1236
        kap=mp.mpf(k)/n; wr,wc=saddles(c,kap); w=wc[0]
        Zc=-mp.exp(n*h(w,c,kap))*R(w)*G(w)/w/mp.sqrt(2*mp.pi*n*h2(w,c,kap))
        if mode=='ideal': main=mp.exp(mp.loggamma(n-q+k)-mp.loggamma(k+1)-mp.loggamma(n-q)); z=-2*Zc/main
        else:
            x=wr[0]; main=mp.exp(n*h(x,c,kap))*R(x)*G(x)/x/mp.sqrt(2*mp.pi*n*h2(x,c,kap)); z=2*Zc/main
        # beta/main = 1 + Re z' with z' the complex oscillating ratio (sign absorbed); negative needs Re z' < -1
        zz = z
        if mp.re(zz)>=0: continue
        s=(-mp.log(abs(zz))-mp.log(-mp.re(zz)/abs(zz)))/FC[mode]
        if best is None or s<best[0]: best=(s,k)
    return best
if __name__=='__main__':
    for mod in sys.argv[1].split(','):
        for n in map(int,sys.argv[2].split(',')):
            s,k=eps_model(mod,n); print(mod,n,'eps_model=%+.5f'%s,'k_bind=%d'%k,flush=True)
