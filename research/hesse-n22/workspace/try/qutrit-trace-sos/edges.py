import os
from master import Grid,Program,hi,charge,clock
import numpy as np
import sys
class Edges(Program):
    def __init__(self,N,pivots,lo,nx=19,D=2,extra=2,count=True,hi0=None,tight=0):
        self.pivots=pivots
        def tag(p,s):return np.searchsorted(pivots,s)
        upper=10*(lo if hi0 is None else hi0)
        s=np.unique(np.r_[np.geomspace(lo,upper,N+1),1.])
        if tight:s=np.unique(np.r_[s,pivots,np.array(pivots)+1e-8])
        pp=np.linspace(1/(3*N),1/3,N)
        g=Grid(nx,pp,s,lo,hi0,tag=tag)
        super().__init__(g,len(pivots)+1,D,extra,radius=100,count=count)
        self.init=0
    def cost(self,t,lim=100,eps=1e-6):
        a=self.a;ix=np.arange(self.m,dtype=np.int32)
        a.changeColsBounds(self.m,ix,t,t)
        for it in range(lim):
            a.run()
            if a.getModelStatus()!=hi.HighsModelStatus.kOptimal:
                print(a.getModelStatus(),flush=True)
                a.clearSolver();a.run()
            assert a.getModelStatus()==hi.HighsModelStatus.kOptimal,a.getModelStatus()
            sol=a.getSolution()
            z=np.array(sol.col_value)
            mx,k=self.paircuts(z)
            if not k or mx<eps:
                c=-np.array(sol.col_dual[:self.m])
                return z,c,mx,it
        raise RuntimeError('incomplete')
if __name__=='__main__':
    Z=np.load('../qutrit-cost-colors/smooth.npz')['Z'][:148]
    for tight in [0,1]:
        for N in map(int,sys.argv[1:]):
            t0=clock()
            e=Edges(N,[.85],.4,tight=tight,count='NO' not in os.environ)
            z,c,mx,it=e.cost(Z)
            print(N,tight,e.g.n,e.g.w,z[-1],c@Z,mx,it,clock()-t0,flush=True)
