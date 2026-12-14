"""Reproduce the exact same 6300 frames, and optimize the complete D^2 contact game numerically."""
import numpy as np,sys,time,csv
from concurrent.futures import ProcessPoolExecutor
import sweep
import volume
kinds=['complex','real','skew','flag','cluster','basis','sic']
def frames(k):
    for n in range(7,10):
        for kind in kinds:
            for j in range(k):
                X,p=sweep.frame(n,kind)
                yield n,kind,X,p
def stress(job):
    n,kind,X,p=job
    Q=abs(X@X.conj().T)**2
    nu=p@(Q*Q)@p-1/6
    c=np.linalg.eigvalsh(np.sqrt(p[:,None]*p)*(Q-1/3))
    G=volume.probs(X,p,2.)
    try:v,A,z,m=volume.stress(X,p,G)
    except Exception as e:
        print('ERROR',kind,n,nu,type(e),flush=True)
        return [n,kind,nu,max(c),min(p),max(p)]+[np.nan]*6
    eig=np.linalg.eigvalsh(A)
    s=eig.sum(1)
    price=s*s@m
    bias=(eig[:,2]-eig[:,1])**2@m
    low=eig[:,1]/s
    return [n,kind,nu,max(c),min(p),max(p),v,price,bias,min(low),max(low),np.min(eig)]
def run(k,workers):
    jobs=list(frames(k));t=time.monotonic();z=[]
    with open('scores.csv','w') as stream,ProcessPoolExecutor(max_workers=workers) as pool:
        out=csv.writer(stream)
        out.writerow(['id','n','kind','nu','cmax','pmin','pmax','visibility','price2','gap2','small_share','large_share','psd_error'])
        for i,row in enumerate(pool.map(stress,jobs,chunksize=8)):
            out.writerow([i]+row)
            z.append(row[6])
            if (i+1)%k==0:
                begin=i+1-k
                ix=begin+int(np.nanargmin(z[begin:]))
                n,kind,X,p=jobs[ix];G=volume.probs(X,p,2)
                v,A,sol,m=volume.stress(X,p,G)
                print(n,kind,'frame',ix,'min',round(v,10),'wall',round(time.monotonic()-t,1),flush=True)
                np.savez('low_'+str(n)+'_'+kind+'.npz',X=X,p=p,id=ix,prob=G,v=v,A=A,sol=sol,m=m)
                stream.flush()
    print('cases',len(z),'finished',sum(np.isfinite(z)),'min',np.nanmin(z))
if __name__=='__main__':run(*map(int,sys.argv[1:]))

