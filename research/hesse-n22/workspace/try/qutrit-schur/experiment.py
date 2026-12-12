from high import *
from schur import solve
Gram.solve=solve
import bench
def select(A):
    G=(A@A.T).toarray()
    sc=1/np.maximum(np.sqrt(G.diagonal()),1e-12)
    _,r,p=la.qr(G*sc[None,:]*sc[:,None],pivoting=True)
    return sorted(p[:sum(abs(r.diagonal())>1e-11)])
bench.selection=select
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),*map(int,sys.argv[4:]))
