# t-plane form of the constants: t = wR(w) = w(1+w)/(1+w+w^2). Tangency |t_c| = t_0 (ideals) or t_r (quotients),
# F_c = log|1-t_c| - log(1-t_compet), oscillation frequency theta = arg(t_c)/(2 pi) per unit k; continued fractions.
from consts import *
mp.mp.dps=50
def cf(x,N=14):
    a=[];
    for _ in range(N):
        i=int(mp.floor(x)); a.append(i); x=x-i
        if x==0: break
        x=1/x
    return a
for mode,G,lab in (('ideal',one,'I'),('ideal',g,'J'),('quot',one,'SI'),('quot',g,'SJ')):
    c0,k0,Fc,L,c1=c1_of(mode,G)
    wr,wc=saddles(c0,k0); w=wc[0]; tc=w*R(w)
    tcomp = k0/(1-c0+k0) if mode=='ideal' else wr[0]*R(wr[0])
    print(lab,'c0=',mp.nstr(c0,30),'kap*=',mp.nstr(k0,20),'c1=',mp.nstr(c1,20))
    print('   t_c=',mp.nstr(tc,15),' |t_c|=',mp.nstr(abs(tc),15),' t_compet=',mp.nstr(tcomp,15),
          ' theta=arg t_c/2pi=',mp.nstr(mp.arg(tc)/(2*mp.pi),15))
    print('   F_c=',mp.nstr(Fc,15),' log|1-t_c|-log(1-t_comp)=',mp.nstr(mp.log(abs(1-tc))-mp.log(1-tcomp),15),
          ' |F_kk|/2=',mp.nstr(-mp.diff(lambda x:gap(c0,x,mode),k0,2)/2,15))
    print('   CF(c0)=',cf(c0),' CF(theta)=',cf(abs(mp.arg(tc))/(2*mp.pi)))
