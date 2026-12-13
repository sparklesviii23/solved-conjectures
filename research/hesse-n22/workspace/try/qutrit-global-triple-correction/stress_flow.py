from flow import *
from concurrent.futures import ProcessPoolExecutor
import gzip,struct
def atlas():
    with gzip.open('../qutrit-six-label-atlas/directions.bin.gz','rb')as f:
        while True:
            d=f.read(13)
            if not d:break
            key=d[:12].strip(b'\x00').decode();n=d[12]
            r=normalize(np.frombuffer(f.read(48*n),dtype='<c16').reshape(n,3))
            u=np.linalg.lstsq(P(r).reshape(n,9).T,I.ravel(),rcond=1.e-10)[0].real
            if min(u)>1.e-10 and np.linalg.norm(r.T@(u[:,None]*r.conj())-I)<1.e-7:yield key,r,u
def paths():
    rng=np.random.default_rng(11623)
    for name,r,u in frames():
        for n in range(len(r),10):
            for h in range(10):
                Z=r*np.sqrt(u[:,None])
                while len(Z)<n:
                    i=rng.integers(len(Z));Z[i]*=.5**.5;Z=np.vstack([Z,Z[i]])
                a=rng.normal(size=Z.shape)+1j*rng.normal(size=Z.shape)
                for scale in [1.e-6,1.e-5,1.e-4,.001,.005,.01,.03,.05,.1,.3]:
                    yield f'{name}_{n}_{h}_{scale}',*rayframe(pack(Z+scale*a))
def job(row):
    name,r,u=row
    a,b,it,y,U=solve(r,u)
    err=np.max(abs(star(U)@U-I))
    return name,len(r),a,b,it,err,np.linalg.norm(r.T@(u[:,None]*r.conj())-I)
if __name__=="__main__":
    with ProcessPoolExecutor(int(sys.argv[1]))as ex:
        for f in [paths,atlas]:
            rows=list(f())
            hits=0;bad=0;worst=1.
            with open(f.__name__+'.csv','w',buffering=1)as fp:
                fp.write('name,n,initial,final,iterations,unitarity,frame\n')
                for i,t in enumerate(ex.map(job,rows,chunksize=8)):
                    fp.write(','.join(map(str,t))+'\n')
                    hits+=t[2]<vh-1.e-8;bad+=t[3]<vh-1.e-8;worst=min(worst,t[3])
                    if i%500==499:print(f.__name__,i+1,hits,bad,worst,flush=True)
            print(f.__name__,'total',len(rows),hits,bad,worst,flush=True)
