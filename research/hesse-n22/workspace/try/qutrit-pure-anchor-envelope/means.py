from test import *
import test,pair
def extend(row,n,N,q):
    L=data(row,n,N,q)
    x,y,r,b=row
    f=basis(x,n);g=basis(y,n)
    out=[]
    for i,mu in zip([1,2],(Ma,Mb)):
        for t in range(n):
            out.append((D[i+4]-mu*D[0])*f[t]+(D[i]-mu*D[0])*g[t])
    return np.vstack([L[:11*n],np.array(out)[:,:9],L[11*n:]])
def withrange(row,v):
    M,b,c=pair.program0(row,v)
    R=3/(1-v)-2
    ex=np.stack([L for t in [traces[1],traces[2]] for L in (t-lo*D[0],R*hi*D[0]-t)])
    if amin:
        ex=np.vstack([ex, D[1]-amin*D[0],D[5]-amin*D[0]])
    return sp.vstack([M,-sp.csc_matrix(ex)],format='csc'),np.r_[b,np.zeros(len(ex))],c+[cl.NonnegativeConeT(len(ex))]
pair.program0=pair.program
pair.program=withrange
test.data=extend
test.fit=lambda a,n:fit(a,n*13//11)
if __name__=="__main__":
    Ma,Mb,lo,hi,amin=map(float,sys.argv[1:6])
    rows=np.array(list(lattice(6,6)))
    test.test(rows,6,6,2,sys.argv[6],loops=12)
