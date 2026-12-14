"""Discover a mesh of affine majorants with SciPy and check every vertex rationally."""
import sys
import best
import vertices as v
from fractions import Fraction as F
def fit(n,name):
    with open(name,'w') as f:
        for i in range(n+1):
            for j in range(n+1):
                y=[F(1),v.node(i,n),v.node(i,n)*F(j,n)]
                raw=best.upper(list(map(float,y))) if i else [float(v.q),float(v.alpha),float(v.alpha)]
                for eps in (1,5,20,100,1000,10000,100000,1000000,10000000):
                    nums=[int(round(x*10**11))+eps for x in raw]
                    if v.upperok(y,[F(z,10**11) for z in nums]):break
                else:raise ArithmeticError((i,j))
                print(i,j,*nums,file=f)
    data=v.read(n,name)
    print('rational checks passed',(n+1)**2,'vertices')
if __name__=='__main__':fit(int(sys.argv[1]),sys.argv[2])
