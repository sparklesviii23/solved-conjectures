from lift import *
import weighted as wt
from weighted import monomials,info
import compact
import sys
import time
def plus(out,V):
    for i in range(3):out[1][i]=out[1][i]+V[i]
def slackcols(name,degree,kind,mons):
    for bi,n,ops in wt.raw(degree,kind=='scalar'):
        cols=[]
        for W in ops:
            z={k:blank() for k in axes}
            for p,q,Y0,Y1,Y2 in mons(W):
                if p>=q:plus(z[p,q],[Y0,Y1,Y2])
                if p<=q:plus(z[q,p],[Y1.perm(swap),Y0.perm(swap),Y2.perm(swap)])
            cols.append(dict(monomials(z)))
        yield (name,bi),n,cols
def trP(W,i):
    # tr(W P_i)
    return W.c+sum((m*G[j,i]*G[i,k] for (k,j),m in W.B.items()),P())
def mark(a,M,D,kind,h0,h1,alpha):
    R=1/alpha-2
    for p,q in [(1,1),(1,0),(0,1),(0,0)]:
        if h1:
            def tilted(W):
                yield p,q,W,A(),W*(-h0)
                yield p+1,q,A(),A(),W*(-h1)
            yield from slackcols(('tilt',p,q),D,'scalar',tilted)
        if M and kind>=1:
            def low(W):
                yield p,q,A(),A(),W*(M-(1-a)*h0)
                yield p+1,q,W*F(-1,9),A(),W*(h0*F(1,9))
                yield p,q+1,A(),W*F(-1,9),W*(h0*F(1,9))
            def high(W):
                yield p,q,A(),A(),W*((1-a)*R-M)
                yield p+1,q,W*F(1,9),A(),W*(-R*F(1,9))
                yield p,q+1,A(),W*F(1,9),W*(-R*F(1,9))
            if p>=q:
                yield from slackcols(('low',p,q),D,'scalar',low)
                yield from slackcols(('high',p,q),D,'scalar',high)
        if kind>=2 and p+q>=1:
            for j in range(3):
                if j==2 and q>p:continue
                def capacity(W):
                    for u,v,poly in [(0,0,W.tr()-trP(W,2)*(3*a)),(1,0,trP(W,0)*F(-1,3)),(0,1,trP(W,1)*F(-1,3))]:
                        op=[A(),A(),A()];op[j]=I*poly
                        yield (p+u,q+v,*op)
                yield from slackcols(('capacity',j,p,q),D-2 if D>6 else D,'operator',capacity)
def setup2(a,M,D,H,alpha,od,b,s,t,k,ex=2,extra=1,kind=1,tilt=0):
    # Homogeneous prior, dynamic trace selection and contact capacity slacks.
    h0=(1/(1+tilt*a) if tilt>=0 else 0)
    h1=(tilt/(9*(1+tilt*a)) if tilt>=0 else 1/(9*a))
    ratio0=max(h0,alpha/(1-2*alpha))
    orig=wt.gramcols;apply0=wt.apply
    def ratios(c,ratio):
        if c==(0,0,0):return ratio
        return {(i,j):(ratio0 if j==c[2] else v) for (i,j),v in ratio.items()}
    def gr(c,D,ratio,alpha):return orig(c,D,ratios(c,ratio),alpha)
    def ap(out,c,mode,i,j,M,ratio,alpha):return apply0(out,c,mode,i,j,M,ratios(c,ratio),alpha)
    wt.gramcols=gr;wt.apply=ap
    try:
        o,z=allcols(a,M,D,H,ex,extra)
        def ordinary():
            for i,V in enumerate(o):yield ('W',i),0,[dict(expand(V))]
            for key,n,vs in wt.normal_data(D,H,M,alpha,od):
                if n>0:yield key,n,vs
        def second():
            for i,V in enumerate(z):yield ('W',i),0,[dict(monomials(V))]
            for key,n,vs in wt.atom_weights(a,M,D,H,alpha,b,s,t,k):
                if n>0:yield key,n,vs
            yield from mark(a,M,t,kind,h0,h1,alpha)
        ans=info(ordinary()),info(second())
    finally:wt.gramcols=orig;wt.apply=apply0
    return ans
def main():
    compact.setup=lambda *args:setup2(*args,int(os.getenv('EX',2)),int(os.getenv('EXTRA',1)),int(os.getenv('FILL',1)),float(os.getenv('TILT',0)))
    compact.run(*map(float,sys.argv[1:3]),*map(int,sys.argv[3:10]),*map(float,sys.argv[10:]))
if __name__=='__main__':main()
