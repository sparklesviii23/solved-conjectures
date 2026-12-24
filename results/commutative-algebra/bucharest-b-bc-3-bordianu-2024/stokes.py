# Quotient case: Stokes line kappa_S (Im h(w_c) = Im h(w_r) = 0) where the conjugate pair switches on;
# scan of the gap function at c = c0 (it must be < 0 on the relevant range except at kappa*).
from saddle import *
mp.mp.dps=30
c0Q=mp.mpf('0.438198676101709063907092748502'); c0I=mp.mpf('0.784240817821717608645460823553')
kS=mp.findroot(lambda k: mp.im(h(saddles(c0Q,k)[1][0],c0Q,k)), 0.1226)
print('quotient Stokes line kappa_S =',mp.nstr(kS,12),' gap there =',mp.nstr(gap(c0Q,kS,'quot'),8))
for mode,c0,lo,ks in (('quot',c0Q,kS,mp.mpf('0.16473084926345461974')),('ideal',c0I,mp.mpf('0.0085'),mp.mpf('0.23955420416242905567'))):
    N=4000; worst=-1; arg=None
    for i in range(N+1):
        k=lo+(c0-0.0005-lo)*i/N
        if abs(k-ks)<0.02: continue
        if not saddles(c0,k)[1]: print("   no complex pair at kappa=%.4f"%float(k)); break
        v=gap(c0,k,mode)
        if v>worst: worst,arg=v,k
    print(mode,'max gap(c0,kappa) over [%.4f,c0-0.0005] minus |kappa-kappa*|<0.02: %s at kappa=%s'%(float(lo),mp.nstr(worst,6),mp.nstr(arg,6)))
    # near kappa*: quadratic
    print('   gap(c0,kappa*+-0.02)=',mp.nstr(gap(c0,ks-0.02,mode),6),mp.nstr(gap(c0,ks+0.02,mode),6))
