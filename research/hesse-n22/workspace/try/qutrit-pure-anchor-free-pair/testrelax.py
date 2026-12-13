from local import *
from minors import Minors
def probes():
    d=np.load('interim.npz')['records']
    seen=[]
    for h in d[np.argsort(d[:,0])]:
        r=rays(h[2:])
        if min([1.]+[np.linalg.norm(r-x)for x in seen])<.025:continue
        seen.append(r)
        yield r
        if len(seen)>=30:break
    for row in geometry(5,1179):yield row
def run(level):
    start=time.perf_counter()
    good=[];b=[];err=0;bad=0;inf=0
    for i,r in enumerate(probes()):
        o=Minors(r,level=level)
        F=profile(r,5,6,2,1)
        M=np.einsum("i,ijk->jk",coeffs,F)
        q=np.einsum('ij,ijt->t',M,o.Q[:9,:9])
        o.s.update(q=q)
        t=o.s.solve()
        if 'Solved' not in str(t.status) or max(t.r_dual,t.r_prim)>1.e-6:
            if "Infeasible" in str(t.status):inf+=1
            else:err+=1
            continue
        X=o.Q[:9,:9]@np.array(t.x)
        val=np.sum(M*X)
        if val<0:bad+=1;b.append(r)
        good.append(val)
        print(i,round(val,7),r.round(6),np.linalg.eigvalsh(X).min(),flush=True)
    if good:print("level",level,"kept",len(good),"inf",inf,"skipped",err,"negative",bad,"min",min(good),"time",time.perf_counter()-start)
    np.savez('test'+str(level)+'.npz',rows=b)
if __name__=="__main__":run(int(sys.argv[1]))
