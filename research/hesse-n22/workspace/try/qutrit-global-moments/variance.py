"""Prescribe the second probability moment and optional trace-weighted analogue."""
from quartic import *
import sdp,quartic
os.environ['Q']='2'
def variance(D,inc,h,b=0):
    vv=add(V,V);ww=add(W,W)
    for e in [ZERO,U,V,UV]:
        r=one
        for ell in range(D+2):
            for i,M in [(0,I*r),(0,Y*r)]+([(3,I*r)] if inc else []):
                yield [(add(e,ww),i,M),(e,i,M*(-9*h/7)),(add(e,UU),i,M*F(1,7)),(add(e,vv),i,M*F(1,7))]
            if b and inc:
                yield [(add(e,ww),2,I*r),(e,3,I*(r*(-9*b/7))),(add(e,UU),0,I*(r*F(1,7))),(add(e,vv),1,I*(r*F(1,7)))]
            r=r*(2*xx-1)
    for e in [ZERO,U]:
        for i in ([0,3] if inc else [0]):
            yield [(add(e,vv),i,I),(e,i,I*(-9*h/8)),(add(e,UU),i,I*F(1,8))]
        if b and inc:
            yield [(add(e,vv),1,I),(e,3,I*(-9*b/8)),(add(e,UU),0,I*F(1,8))]
    if inc:
        yield [(UU,3,I),(ZERO,3,I*(-h))]
        if b:yield [(UU,0,I),(ZERO,3,I*(-b))]
def upper(D,inc,alpha,m,a,b,c,k=0):
    for e in (U4,U3,U3V,U2V2):
        if e not in E:E.append(e)
    h=F(os.getenv('H','1.25'));t=F(os.getenv('T','0'))
    for j,f in enumerate(variance(D,inc,h,t)):yield ('moment',j),0,[writefields(fields(f))]
    yield from quartic.gram(D,inc,alpha,m,a,b,c,k)
    if os.getenv('SLACK'):
        # sum of omitted squares minus linear bound from the remaining total
        for e,inds in [(ZERO,[0,3]),(U,[0,1,3]),(UV,[0,2,3])]:
            for i in inds:
                if i==3 and not inc:continue
                for bi,n,ops in wt.raw(6,True):
                    cols=[]
                    for H in ops:
                        l=[(e,i,H*(9*h-F(81,6)))]
                        for x in [U,V,W]:
                            l.extend([(add(e,x),i,H*3),(add(e,add(x,x)),i,H*F(-7,6))])
                        for x in [UV,add(U,W),add(V,W)]:
                            l.append((add(e,x),i,H*F(-1,3)))
                        cols.append(writefields(fields(l)))
                    yield ('sq',e,i,bi),n,cols
sdp.gram=upper
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
