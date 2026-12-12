import os
os.environ['FAST']='1'
from fast import *
def polish(path,iters):
    data=dict(np.load(path))
    x=data.pop('x')
    d,s,L,nf=generate(data['deg'],int(data['n']),float(data['v']),int(data['pdeg']))
    M,ids=matrix(d)
    m=M.shape[1];r=selection(M)
    sc=np.ones(m);tbl={}
    p=nf+1
    for b in s:
        k=np.empty((b,b),int)
        for j in range(b):
            for i in range(j+1):
                if i!=j:sc[p]=1/np.sqrt(2)
                k[j,i]=k[i,j]=p;p+=1
        tbl.setdefault(b,[]).append(k)
    tbl=[np.array(t) for t in tbl.values()]
    A=(M[r]@sparse.diags(sc)).tocsr()
    inv=la.cho_factor((A@A.T).toarray())
    def lin(x):return x-A.T@la.cho_solve(inv,A@x)
    def cone(x):
        y=x*sc
        for t in tbl:
            w,v=np.linalg.eigh(y[t]);y[t]=(v*w.clip(0)[:,None,:])@v.transpose(0,2,1)
        return y/sc
    x=x/sc
    for i in range(iters+1):
        y=cone(x)
        z=lin(2*y-x)
        x+=1.55*(z-y)
        if i in (0,1,5,20,50,100,iters) or i%250==0:
            print(i,y[nf],max(abs(M@(sc*y))),sum(abs(M@(sc*y))),la.norm(z-y),flush=True)
            np.savez('polished.npz',x=sc*y,**data);np.savez('flat.npz',x=sc*z,**data)
if __name__=='__main__':polish(sys.argv[1],int(sys.argv[2]))
