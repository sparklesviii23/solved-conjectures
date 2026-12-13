from guard import *
from optimize import initial
def fresh(src,seed,count,N,tag):
    d=np.load(src+'.npz');z=d['z']
    start=time.perf_counter()
    rows=list(danger(geometry(N,seed)))
    vals=[];xs=[];geom=[]
    best=1.
    for j,S,X in initial(rows,count):
        G=profile(rows[j],5,6,2,1)
        M=np.einsum('t,tij->ij',z,G)
        initial_values=np.einsum("ab,ta,tb->t",M,X,X)
        candidate=[oracle(S,X[k:k+1],M,-1,steps=12) for k in np.argsort(initial_values)[:2]]
        x,b=min(candidate,key=lambda t:t[1])
        vals.append(b);xs.append(x);geom.append(rows[j])
        if b<best:best=b
        if len(vals)%200==0:print('step',len(vals),'miss',sum(t<0 for t in vals),'min',best,'time',time.perf_counter()-start,flush=True)
    print("tested",len(vals),"miss",sum(t<0 for t in vals),"min",best)
    for k in np.argsort(vals)[:5]:print(vals[k],np.array(geom[k]),xs[k])
    np.savez(tag+".npz",X=xs,rows=geom,vals=vals)
if __name__=="__main__":fresh(sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5])
