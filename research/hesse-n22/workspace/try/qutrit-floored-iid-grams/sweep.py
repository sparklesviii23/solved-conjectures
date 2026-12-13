from stress_floor import *
from contextlib import redirect_stdout
def job(x):
    tag,d,n,nu,it,degree,level,seed=x
    with open(tag+'.log','w',buffering=1)as fp,redirect_stdout(fp):
        # Shared training enrichment, independent of the final fresh sample.
        old=np.load("six35-fresh.npz")
        extra=old['rows'][np.argsort(old['vals'])[:38]]
        compute(tag,d,n,nu,it,degree,level,seed,0,extra)
    a=np.load(tag+'.npz')
    if a['gap']<=1.e-7:return tag,'collapsed',float(a['gap'])
    with open(tag+'-fresh.log','w',buffering=1)as fp,redirect_stdout(fp):
        stress(tag,8,70121,1,24)
    y=np.load(tag+'-fresh.npz')
    return tag,float(a['gap']),int(sum(y['vals']<-1.e-7)),len(y['vals']),min(y['vals'])
def plan(run):
    if run=='six':
        for d in [35,25,30,20,15,40,5]:yield ('s%02d'%d,d/100,6,0.,30,3,7,3158)
    if run=='nine':
        for d,nu in product([35,40,30,45],[30,10,3,1]):
            yield ('g%02d_%02d'%(d,nu),d/100,9,nu/1000,30,3,7,3158)
if __name__=="__main__":
    with ProcessPoolExecutor(int(sys.argv[2]))as ex:
        for j in ex.map(job,list(plan(sys.argv[1]))):print(*j,flush=True)
