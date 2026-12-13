from cells import *
def differences(M):
    return [np.min(np.take(M,np.arange(1,5),axis=i)[tuple(slice(None,None,5)if l!=i else slice(None)for l in range(4))]) for i in range(4)]
def predict(M):
    A=M.reshape((6,)*4)
    d=[]
    for j in range(4):
        T=np.moveaxis(A,j,0)
        U=T[1:-1]
        bad=(U<0)
        gain=(np.linspace(.8,.2,4)[:,None,None,None]*T[0]+np.linspace(.2,.8,4)[:,None,None,None]*T[5]-U)
        d.append((np.maximum(-U,0.)*np.maximum(gain,0.)).sum())
    return np.argmax(d)
def survey(n=8,N=350):
    db=connect()
    tasks=list(boxes(n,1))+list(boxes(n,-1))
    np.random.default_rng(998).shuffle(tasks)
    out=[];t0=time.perf_counter()
    for sign,box in tasks:
        Z=encode(db,sign,box)
        if Z is None:continue
        A=evaluate(sign,box,Z)
        vert=A[(slice(None,None,5),)*4].min()
        trace=np.linalg.norm(Z,axis=1).max()/unit
        out.append([sign,*box,A.min(),vert,trace,*differences(A),predict(A)])
        if len(out)==N:break
    print(len(out),"s",time.perf_counter()-t0)
    Y=np.array(out)
    print("q25/med/q75",np.quantile(Y[:,9:-1],[.25,.5,.75],axis=0))
    print("success",sum(Y[:,9]>0),"failing edges",np.sum(Y[:,12:-1]<0,axis=0))
    print("axis",Counter(Y[Y[:,9]<0,-1]))
    for q,r in [(0,1),(1,5),(5,30),(30,300)]:
        T=Y[(Y[:,11]>=q)&(Y[:,11]<r)]
        if len(T):print(q,r,len(T),np.mean(T[:,9]>0),np.median(T[:,9:-1],axis=0))
    np.savetxt("edges"+str(n)+".txt",Y,fmt="%.9g")
if __name__=="__main__":survey()
