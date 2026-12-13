from optimize import *
def ladder(rows):
    for x,y,r,b in rows:
        phi=np.angle(r+1j*b)
        for t in range(3):
            if t==0:yield x,y,r,b
            if t==1:yield x,y,np.cos(phi),np.sin(phi)
            if t==2:yield x,y,2*phi/np.pi-1,0.
def adapt(src,out,n,hn,degree,mixed,count,rounds,seed):
    t=time.perf_counter()
    d=np.load(src+'.npz');rows=list(d["rows"]);indices=list(d['idx']);xs=list(d['X'])
    features={}
    fn=lambda j:profile(rows[j],n,hn,degree,mixed)
    def refresh():
        for j in np.unique(indices):
            if j not in features:features[j]=fn(j)
    refresh()
    samples=[np.einsum('iab,a,b->i',features[j],x,x) for j,x in zip(indices,xs)]
    free=27*n
    print('start',len(features),len(samples),len(samples[0]),flush=True)
    for it in range(rounds):
        z,gap,weights=fit(np.array(samples),free)
        act=set(np.array(indices)[weights>1.e-9])
        np.savez(out+'.npz',rows=rows,X=xs,idx=indices,z=z,gap=gap,weights=weights)
        print(it,'active',len(act),'gap',gap,'cuts',len(samples),'time',time.perf_counter()-t,flush=True)
        if gap<1.e-7:return
        tests=0;bad=0;no=0;low=1.;lse=None
        def addrow(j,row,O,X,G):
            nonlocal bad,no,low,lse,tests
            M=np.einsum('t,tij->ij',z,G)
            x,b=oracle(O,X,M,-1.,steps=7)
            if b<low:low=b;lse=row,x
            tests+=1
            if b>=gap*.94:return
            if b<0:bad+=1
            no+=1
            if j is None:
                j=len(rows)
                rows.append(row);features[j]=G
            samples.append(np.einsum('iab,a,b->i',G,x,x))
            indices.append(j);xs.append(x)
        record={}
        for i,j in enumerate(indices):record.setdefault(j,[]).append(xs[i])
        for j in sorted(act):
            addrow(j,rows[j],Oracle(rows[j]),np.array(record[j]),features[j])
        probe=np.array(list(ladder(geometry(count,seed+it))))
        for j,O,X in initial(probe,1):
            row=probe[j]
            addrow(None,row,O,X,profile(row,n,hn,degree,mixed))
        print('  tested',tests,'violations',bad,'new cuts',no,'low',low,'at',lse,flush=True)
        if bad==0 and it>=4:break
if __name__=="__main__":adapt(*sys.argv[1:3],*map(int,sys.argv[3:]))
