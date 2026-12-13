"""Numerical LP discovery. All final bases must be checked by verify.py."""
from price import *
import price,actions
import gzip,json,sys,time
from pathlib import Path
import regions
from scan import coarse
here=Path(__file__).parent.resolve()
with gzip.open(here.parent/'qutrit-circular-jung'/'coupling.json.gz','rt')as f:
    data=json.load(f)
levels=[(t/d,c/d)for (u,d,t,c),tree in data]
def bound(p):
    P=np.maximum(0,p)
    a=P[:,0]*P[:,1];b=P[:,2]
    best=np.sqrt(.75*b)
    for t,c in levels:
        best=np.maximum(best,(a>=t*t*b*(1+1.e-10))*c*np.sqrt(b))
    return np.maximum(best,np.sqrt(a))
actions.double=price.double=bound
def boundary():
    u=np.unique(np.r_[np.linspace(.001,.25,400),np.linspace(.25,.999,180),np.geomspace(.00001,.03,100)])
    p=[]
    for t,c in levels:
        v=(t*t+1.e-9)*(1-u)/(u+t*t+1.e-9)
        p.append(np.column_stack([u,v,1-u-v]))
    p.extend([np.column_stack([u,1-u,np.zeros_like(u)]),np.column_stack([u,np.zeros_like(u),1-u])])
    x=np.concatenate(p)
    x=np.r_[x,x[:,[1,0,2]]]
    k=10**11
    q=np.rint(x*k).astype(np.int64)
    q[:,2]=k-q[:,0]-q[:,1]
    q=q[np.min(q,axis=1)>=0]
    x=q/k
    f=bound(x)
    for g,h in [(2,0),(2,1),(0,2),(1,2)]:
        P,Q=1-x,x if g+h==3 else np.zeros_like(x)
        A,B=f,single(Q[:,::-1])
        if h==2:
            P,Q,A,B=Q[:,::-1],P[:,::-1],B,A
        V=np.column_stack([np.ones(len(x)),P,Q,A,B])
        R=np.column_stack([np.broadcast_to([g,h,k],(len(x),3)),np.rint(k*P),np.rint(k*Q)]).astype(np.int64)
        yield V,R
base=price.best
def best(y):
    for V,R in precomputed:
        a=V@y
        j=np.argmax(a)
        if a[j]>1.e-8:yield R[j].tolist(),V[j]
    yield from base(y,sweeps=20,seeds=4)
precomputed=list(boundary())
price.best=best
def create():
    fit=Fit([4,6,8])
    for i in [0,1]:
        C=np.array(fit.rules)[:,i]==3
        fit.W[7+i,C]=np.sqrt(.75)
    return fit
def probe():
    fit=create()
    for case in ("end","mid"):
        for x,y in [(0,.5),(.5,1.),(.5,.99),(.5,.95),(.4,1.),(.4,.99),(.5,.9),(.45,.8),(.2,.6),(.4,.5),(.5,.5),(.1,.5),(.02,.5),(.01,.5),(.001,.5),(.03,.44),(.1,.35),(.25,.5),(.33333,.33333)]:
            if case=="mid" and(x+y>1 or x>y):continue
            v,items=fit.solve(point(case,x,y),1,18)
            print(case,x,y,round(v,8),len(fit.rules),flush=True)
def scan(seq,goal,steps,out):
    start=time.perf_counter()
    fit=create()
    data={'roots':seq}
    for case in ['end','mid']:
        V=regions.vertices(case,seq)
        low=[];cand=[]
        for i,(x,y) in enumerate(V):
            p=regions.envelope(case,seq,x,y)
            v,items=fit.solve(list(map(float,p)),goal+1.e-6,steps)
            cand.append(items)
            low.append((round(v,9),round(float(x),8),round(float(y),8)))
            if v<goal:print('miss',case,low[-1],len(fit.rules),flush=True)
            if (i+1)%200==0:print('step',case,i+1,len(V),min(low),len(fit.rules),time.perf_counter()-start,flush=True)
        print('finished',case,len(V),len(fit.rules),sorted(low)[:6],time.perf_counter()-start,flush=True)
        data[case]=cand
    with gzip.GzipFile(out,"wb",mtime=0)as f:
        f.write(json.dumps(data,separators=(',',':')).encode("ascii"))
if __name__=="__main__":
    if len(sys.argv)==1:probe()
    else:scan(coarse,float(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
