from family import *
from concurrent.futures import ProcessPoolExecutor
def run(job):
    k,d,p=job
    z,x=opt(k,3,d,p,88691,10)
    r,u,A=planes(k,3,*x)
    check=values(r,u,A,None,'M',p,tol=5.e-10)
    N=values(r,u,A,None,'N',p,tol=1.e-9)
    return k,d,p,z,check,N,*x
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex:
        for x in ex.map(run,[(k,d,p)for k in (3,2)for d in (0.,.05,.10,.15,.20,.25,.30,.35,.36,.37,.38,.39,.40,.42,.45)for p in (1.5,2.,2.5)]):
            print(*[round(float(z),9)for z in x],flush=True)
