from run import *
def dataset(batch,seed,wt,mode):
    from scipy.stats import qmc
    n=2**batch
    P=qmc.Sobol(7,seed=seed).random_base2(batch)
    x,y,a,f=P[:,:4].T
    r=np.sqrt(a)*np.cos(np.pi*f)
    b=np.sqrt(a)*np.sin(np.pi*f)
    U=P[:,4:]
    for i in range(len(P)):
        j=i%16
        if j==0:x[i]*=.5;y[i]*=.5
        if j==1:x[i]=0.
        if j==2:r[i]=1.;b[i]=0.
        if j==3:r[i]=-1.;b[i]=0.
        if j==4:b[i]=0.;y[i]=x[i]
        if j==5:r[i],b[i]=np.cos(np.pi*f[i]),np.sin(np.pi*f[i])
        if j==6:r[i]=0.;b[i]=0.
        if j==7:x[i]=y[i]=.25+.25*(x[i]-.5);r[i]=-.8+.2*r[i];b[i]=0.
        if j==8:x[i]=y[i]=0.
        if j==9:x[i]=y[i]=x[i]*.5;r[i]=2*f[i]-1;b[i]=0.
        if j==10:x[i]*=.5;y[i]=0.
        if j==11:x[i]*=.4;y[i]*=.4;r[i]=-.2+.6*r[i];b[i]*=.6
        if j==12 or j==13:x[i]*=.5;y[i]*=.5
        if j==14:y[i]=x[i];b[i]=0.;r[i]=-1.
    R=np.stack([x,y,r,b,np.zeros(n)],axis=1)
    Q,_=build(R)
    w=np.full((n,3),.5)
    if wt:
        w=.1295+.8705*U
        w[1::4]=.25+.5*U[1::4]
        w[2::4]=.36+.28*U[2::4]
    pc=np.einsum('tni,tnj,tn->tij',Q,Q.conj(),w)
    l=np.linalg.eigvalsh(pc)[:,-1]
    if wt and mode=='physical':
        w/=np.maximum(1,l[:,None])
        l=np.minimum(l,1)
    mask=np.min(w,axis=1)>=.1295
    if mode=='physical':mask&=l<1.+1.e-7
    return np.column_stack([R,w])[mask]
def cuts(R,z,v,args,bsize=192):
    seen=0;ok=0;low=1.;out=[]
    for j in range(0,len(R),bsize):
        rows=R[j:j+bsize]
        X,free=features(rows,*args)
        _,Q=build(rows)
        A=np.einsum('i,tij->tj',z,X)
        for i in range(len(rows)):
            O=Oracle(Q[i],0,v)
            val=O.extreme(A[i])
            seen+=1
            if val is None:continue
            ok+=1
            g=A[i]@val
            out.append((g,rows[i],val))
    out.sort(key=lambda t:t[0])
    return out,seen
def test(tag,dst,batch,seed,mode):
    data=np.load(tag+'.npz');args=data['args'];z=data['z'];v=float(data['v'])
    t=time.perf_counter()
    R=dataset(batch,seed,args[-1],mode)
    L,N=cuts(R,z,v,args)
    print(tag,"seen",N,"checked",len(L),"miss",sum(o[0]<-1.e-8 for o in L),"min",L[0][0],"time",time.perf_counter()-t)
    for k in range(min(5,len(L))):
        g,r,a=L[k]
        print(g,r.round(6),"xyzd",np.array(gram(r)).round(6),a.round(6))
    v,r,c=zip(*L);np.savez(dst+'.npz',vals=v,rows=r,cost=c)
if __name__=="__main__":test(*sys.argv[1:3],*map(int,sys.argv[3:5]),sys.argv[5])
