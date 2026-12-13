from trainrank import *
def verify(src,batch,seed):
    d=np.load(src+'.npz');args=d['args'];v=float(d['v'])
    rng=np.random.default_rng(seed)
    R=dataset(batch,seed,3,'physical')
    R=np.column_stack([R,rankdata[rng.integers(len(rankdata),size=len(R))]])
    L=cuts(R,d['z'],v,args)
    print("seed",seed,"sampled",len(R),"checked",len(L),"miss",sum(r[0]<-1.e-8 for r in L),"minimum",L[0][0])
    for g,r,a in L[:5]:
        print(g,"row",r.round(7),"cost",a.round(7))
    print("miss with all weights >=.13174 and all pair sums >=.38715",sum(g<-1.e-8 and min(r[5:8])>=.13174 and sum(r[5:8])-max(r[5:8])>=.38715 for g,r,a in L))
if __name__=="__main__":verify(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
