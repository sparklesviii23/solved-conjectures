from heavy import *
from edges import Edges
class Run(Heavy):
    cost=Edges.cost
if __name__=='__main__':
    f=sys.argv[1]
    r,s0,m=map(float,sys.argv[2:5])
    z=np.load(f+'.npz')['Z']
    for h in map(int,sys.argv[5:]):
        a=Run(heavy(r,s0,m,h),r,s0)
        t=z[:a.m]
        u,c,mx,k=a.cost(t)
        print(h,a.g.n,a.g.w,u[-1],t@c,mx,k,flush=True)
