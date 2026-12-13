from optimize import *
def stress(src,seed,num,count,n,hn,degree,mixed):
    t=time.perf_counter()
    d=np.load(src+'.npz')
    z=d['z']
    rows=geometry(num,seed)
    names=[];vals=[];history=[];records=[]
    for j,O,X in initial(rows,count):
        G=profile(rows[j],n,hn,degree,mixed)
        M=np.einsum('t,tij->ij',z,G)
        x,b=oracle(O,X,M,-1.,steps=7)
        if b<0:
            names.append(j)
            records.append(x)
            vals.append(b)
        history.append(b)
        if len(history)%200==0:print('step',len(history),'low',min(history),'miss',len(vals),'time',time.perf_counter()-t,flush=True)
    np.savez(src+'-stress.npz',idx=names,X=records,rows=rows)
    print('tested',len(history),'miss',len(vals),'min',min(history))
    for j in np.argsort(vals)[:3]:print(vals[j],rows[names[j]],np.round(records[j],6))
if __name__=="__main__":stress(sys.argv[1],*map(int,sys.argv[2:]))
