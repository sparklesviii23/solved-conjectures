from train import *
def verify(src,dst,batch,seed,steps,starts):
    d=np.load(src+'.npz');args=d['args'];v=float(d['v'])
    R=dataset(batch,seed,3,'physical')
    t0=time.perf_counter()
    T=[]
    for j in range(0,len(R),128):
        L=cuts(R[j:j+128],d['z'],v,args,{},-.1,steps,starts,seed+j)
        T.extend(L)
        if j%512==0:print("kept",len(T),"miss",sum(r[0]<-1.e-8 for r in T),"min",min(r[0]for r in T),"time",time.perf_counter()-t0,flush=True)
    T.sort(key=lambda t:t[0])
    print("sampled",len(R),"checked",len(T),"miss",sum(r[0]<-1.e-8 for r in T),"min",T[0][0],"time",time.perf_counter()-t0)
    for g,r,a in T[:5]:print(g,r.round(7),a.round(7))
    print("miss with all weights >=.13174 and all pair sums >=.38715",sum(g<-1.e-8 and min(r[5:8])>=.13174 and sum(r[5:8])-max(r[5:8])>=.38715 for g,r,a in T))
    vals,b,c=zip(*T)
    np.savez(dst+'.npz',vals=vals,rows=b,cost=c)
if __name__=="__main__":verify(*sys.argv[1:3],*map(int,sys.argv[3:7]))
