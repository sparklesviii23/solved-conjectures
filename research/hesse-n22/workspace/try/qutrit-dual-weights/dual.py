"""Numerical pseudo moments for a failed unrestricted polynomial projection."""
from quartic import *
import sdp,quartic,inspect
from stream import StreamIP
import stream
os.environ['Q']='2'
src=inspect.getsource(compact.build).replace('return solver,lambda x:inv@(b-A@x),np.concatenate(sc)','return solver,lambda y:-norm*(y0+solver.T.T@y)')
exec(src,vars(compact))
def solve(v,m,inc=1,a=10,b=8,c=6,D=2):
    t0=clock()
    params=(D,inc,(1-v)/3,m,a,b,c,2)
    C,B,s,keys,sc,tr,ids=wt.assemble(quartic.gram(*params))
    ix=wt.select(C,B,ids)
    solver,dual=compact.build([(C,B,s,keys,sc,tr,ix)])
    print('built',clock()-t0,flush=True)
    X,y,S,f,g,err,it=solver.solve(verbose=True,itmax=int(os.getenv("IT",62)),tol=float(os.getenv("TOL",1.e-8)))
    dy=dual(y)
    d=np.zeros(len(ids))
    d[ix]=dy[:-1]
    print('post',f,g,dy[-1],np.linalg.norm(C.T@d-np.eye(1,C.shape[1],C.shape[1]-1)[0]),clock()-t0)
    if os.getenv('SAVE'):
        np.savez(os.getenv('SAVE'),d=d,ids=np.array([list(e)+[a,b,c,k] for e,a,b,c,k in ids],int),params=params)
if __name__=='__main__':solve(*map(float,sys.argv[1:3]),*map(int,sys.argv[3:]))
