# Leading and constant terms q*(n) = c0 n + c1 + o(1) for the four modules (heuristic saddle-point derivation).
from saddle import *
def c1_of(mode,G):
    cg,kg={'ideal':(0.7842,0.24),'quot':(0.4382,0.165)}[mode]
    c0,k0=crit(mode,mp.mpf(cg),mp.mpf(kg))
    wr,wc=saddles(c0,k0); w=wc[0]
    Fc=mp.diff(lambda x:gap(x,k0,mode),c0)
    amp_c=2*abs(R(w)*G(w)/w)/mp.sqrt(abs(h2(w,c0,k0)))        # times e^{n Re h}/sqrt(2 pi n)
    if mode=='ideal':
        mu=1-c0; amp_0=mp.sqrt((mu+k0)/(k0*mu))*mu/(mu+k0)          # C(m+k-1,k) ~ e^{n h0} amp_0/sqrt(2 pi n)
    else:
        x=wr[0]; amp_0=R(x)*G(x)/x/mp.sqrt(h2(x,c0,k0))
    L=mp.log(amp_c/amp_0)
    return c0,k0,Fc,L,-L/Fc
one=lambda w:1
if __name__=='__main__':
    out={}
    for name,mode,G in (('I','ideal',one),('J','ideal',g),('SI','quot',one),('SJ','quot',g)):
        c0,k0,Fc,L,c1=c1_of(mode,G); out[name]=(c0,c1)
        print(name,'c0=',mp.nstr(c0,25),' kappa*=',mp.nstr(k0,15),' F_c=',mp.nstr(Fc,15),' L=',mp.nstr(L,15),' c1=',mp.nstr(c1,20))
    print('delta_ideal =',mp.nstr(out['I'][1]-out['J'][1],20),' delta_quot =',mp.nstr(out['SI'][1]-out['SJ'][1],20))
