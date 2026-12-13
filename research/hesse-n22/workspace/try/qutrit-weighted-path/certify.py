from restricted import *
import restricted as mod
from fractions import Fraction as Q
import sys
def generate(hs):
    spec(hs)
    create0=mod.create
    def create1(grids,table):
        R,W=create0(grids,table)
        for t,V in table:
            r=Q(str(t))
            for i in [240,255,260,265,270,275,280,282,284,286,288,290,295,300,305,315,330,350,380,410,900,950,980,1000,1010,1030,1040,1050,1056,1059,1060,1065,1070,1080,1100,1130,1150,1170,1200,1250,1300,1400]:
                x=Q(i,10000)
                y=(1-x)*r*r/(x+(1-x)*r*r)
                c=1-x-y
                if x.denominator*y.denominator>10**14:continue
                d=math.lcm(x.denominator,y.denominator,c.denominator)
                A=np.array([int(t*d) for t in (x,y,c)])
                L=math.sqrt(float(x*y+c))*float(V)
                K=math.sqrt(float(y*c))
                for k in (0,1):
                    for h in (0,1):
                        l=[2,k,d,*(d-A),*(k*A)]
                        v=np.r_[1,(d-A)/d,k*A/d,L,k*K]
                        if h:l=[k,2,d,*l[:2:-1]];v=v[[0,6,5,4,3,2,1,8,7]]
                        R.append(list(map(int,l)))
                        W=np.column_stack([W,v])
        return R,W
    mod.create=create1
if __name__=="__main__":
    v=float(sys.argv[1]);goal=float(sys.argv[2])
    generate([(.059,v)])
    scan.scan(additional(),goal,35,'equal')
