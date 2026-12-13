from local import *
from minors import Minors
def probes(b,seed):
    for i,r in enumerate(geometry(b,seed)):
        if i%10==0:r[1]=0.
        if i%10==1:r[3]=0.
        if i%10==2:r[1]=r[0]
        if i%10==3:r[2:]/=np.linalg.norm(r[2:])
        if i%10==4:r[2:]=[1,0]
        if i%10==5:r[:2]=0.
        if i%10==6:r[:2]*=.5
        yield r
def moment(r,level):
    o=Minors(r,level=level)
    M=np.einsum("i,ijk->jk",coeffs,profile(r,5,6,2,1))
    q=np.einsum('ij,ijt->t',M,o.Q[:9,:9])
    for f in [1.,.1,10.]:
        o.s.update(q=q*f)
        t=o.s.solve()
        if 'Infeasible' in str(t.status):return 'inf',None
        if 'Solved' not in str(t.status)or max(t.r_dual,t.r_prim)>1.e-6:continue
        X=o.Q[:9,:9]@np.array(t.x)
        val=np.sum(M*X)
        if np.linalg.eigvalsh(X).min()<-2.e-6:continue
        return float(val),X
    return 'skip',None
def run(level,b,seed,tag):
    t0=time.perf_counter()
    good=[];inf=0;err=0
    N=0;neg=0;low=1.e6
    for i,r in enumerate(probes(b,seed)):
        v,X=moment(r,level)
        if X is None:
            inf+=int(v=="inf")
            err+=int(v!="inf")
        else:
            good.append((v,r,X))
            if v<0:neg+=1
            if v<low or v<0:
                low=min(v,low)
                print("case",i,"score",v,"row",r.round(7),flush=True)
        if (i+1)%64==0:print("seen",i+1,"kept",len(good),"inf",inf,"skipped",err,"negative",neg,"min",low,"time",time.perf_counter()-t0,flush=True)
    v,r,x=zip(*good)
    np.savez(tag+'.npz',vals=v,rows=r,X=x)
if __name__=="__main__":run(*map(int,sys.argv[1:4]),sys.argv[4])
