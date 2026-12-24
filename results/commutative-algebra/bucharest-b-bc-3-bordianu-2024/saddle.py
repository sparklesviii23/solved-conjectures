# Saddle-point constants for hdepth of path/cycle edge ideals and quotients (arXiv:2411.10844, Conj. 3.17).
# Parametrisation (B-BC-1 Lemma 1): beta^q_k(S/I_n) = [w^k] (1+w)^(n-q) R(w)^(q+1-k),  R = (1+w)/(1+w+w^2);
# cycle quotient: extra factor g(w) = (1+2w)/(1+w)^2;  ideals: C(n-q+k-1,k) minus the quotient value.
# Exponent per n: h(w) = (1-c) log(1+w) + (c-kap) log R(w) - kap log w,  c = q/n, kap = k/n.
import mpmath as mp
mp.mp.dps = 40
def R(w): return (1+w)/(1+w+w*w)
def g(w): return (1+2*w)/(1+w)**2
def h(w,c,k): return (1-c)*mp.log(1+w)+(c-k)*mp.log(R(w))-k*mp.log(w)
def h2(w,c,k): return mp.diff(lambda z:h(z,c,k),w,2)
def saddles(c,k):
    # w(1+w)(1+w+w^2) h'(w) = (1-k) w (1+w+w^2) - (c-k)(1+2w) w (1+w) - k (1+w)(1+w+w^2)
    a3=(1-k)-2*(c-k)-k; a2=(1-k)-3*(c-k)-2*k; a1=(1-k)-(c-k)-2*k; a0=-k
    rts=mp.polyroots([a3,a2,a1,a0],maxsteps=200,extraprec=60)
    wr=[mp.re(r) for r in rts if abs(mp.im(r))<mp.mpf(10)**-25 and mp.re(r)>-0.5]  # principal sheet Re w > -1/2
    wc=[r for r in rts if mp.im(r)>mp.mpf(10)**-25]
    return wr,wc
def h0(c,k):  # rate of C(m+k-1,k), m=(1-c)n
    mu=1-c; return (mu+k)*mp.log(mu+k)-mu*mp.log(mu)-k*mp.log(k)
def gap(c,k,mode):
    wr,wc=saddles(c,k); w=wc[0]
    comp = h0(c,k) if mode=='ideal' else h(wr[0],c,k)
    return mp.re(h(w,c,k))-comp      # <= 0 when the oscillating pair is exponentially smaller
def crit(mode,c_guess,k_guess):
    f=lambda c,k: gap(c,k,mode)
    fk=lambda c,k: mp.diff(lambda x:f(c,x),k)
    c0,k0=mp.findroot([f,fk],(c_guess,k_guess))
    return c0,k0
if __name__=='__main__':
    for mode,cg,kg in (('ideal',0.7842,0.24),('quot',0.4382,0.165)):
        c0,k0=crit(mode,mp.mpf(cg),mp.mpf(kg))
        wr,wc=saddles(c0,k0); w=wc[0]
        Fc=mp.diff(lambda x:gap(x,k0,mode),c0); Fkk=mp.diff(lambda x:gap(c0,x,mode),k0,2)
        print(mode,'c0=',mp.nstr(c0,30),'kappa*=',mp.nstr(k0,30))
        print('  w_r=',[mp.nstr(x,20) for x in wr],' w_c=',mp.nstr(w,20),' |w_c|=',mp.nstr(abs(w),20))
        print('  F_c=',mp.nstr(Fc,20),' F_kk=',mp.nstr(Fkk,20))
        print('  theta=arg(w_c R(w_c))/2pi=',mp.nstr(mp.arg(w*R(w))/(2*mp.pi),20),' arg(1+w+w^2)/2pi=',mp.nstr(mp.arg(1+w+w*w)/(2*mp.pi),20))
        print('  log|g(w_c)|=',mp.nstr(mp.log(abs(g(w))),20),' log g(w_r)=',[mp.nstr(mp.log(g(x)),20) for x in wr])
