from grid import *
import price
from fractions import Fraction as Q
import math
original=price.best
def create(grids,table):
    C,Z=scan.library(grids)
    rules=[];weights=[]
    for c,z in zip(C,Z.T):
        g,h=c[:2]
        if max(g,h)>=3:continue
        if max(g,h)==2:
            p=c[3:6] if g==2 else c[:5:-1]
            if not np.any(p==c[2]):continue
        rules.append(c.tolist())
        weights.append(z)
    for r,V in table:
        for i in range(1,36):
            r=Q(str(r))
            x=Q(i,36)
            y=(1-x)*r*r/(x+(1-x)*r*r)
            for a,b in [(x,y),(y,x)]:
                c=1-a-b
                d=math.lcm(a.denominator,b.denominator,c.denominator)
                A=np.array([int(t*d) for t in (a,b,c)])
                B=np.zeros(3,dtype=int)
                L=math.sqrt(float(a*b+c))*float(V)
                K=math.sqrt(float(b*c))
                for k in (0,1):
                    for h in (0,1):
                        l=[2,k,d,*(d-A),*(k*A)]
                        v=np.r_[1,(d-A)/d,k*A/d,L,k*K]
                        if h:l=[k,2,d,*l[:2:-1]];v=v[[0,6,5,4,3,2,1,8,7]]
                        rules.append(list(map(int,l)))
                        weights.append(v)
    return rules,np.vstack(weights).T
def spec(table):
    class Fixed(scan.Fit):
        def __init__(self,grids):
            self.rules,self.W=create(grids,table)
    def extra(y):
        for p,w in original(y):
            if max(p[:2])<=1:yield p,w
    price.best=extra
    scan.Fit=Fixed
def table(hs,a):
    return [(h,math.sqrt(.75*(1-h*h))+.5*h-a*h*h) for h in hs]
if __name__=="__main__":
    for hs in [[.072],[.072,.125],[.072,.1,.15]]:
        for a in [0,.45]:
            print('test',hs,a)
            spec(table(hs,a))
            scan.scan(scan.coarse,.79313,25,'restricted')
