from minors import *
from adapt import ladder
def cut(src,out,level,n,hn,degree,mixed,count,rounds,seed):
    t=time.perf_counter()
    d=np.load(src+'.npz');rows=list(d["rows"]);indices=list(d['idx'])
    exp=d['X']
    if exp.ndim==2:exp=np.einsum('ti,tj->tij',exp,exp)
    xs=list(exp);features={}
    fn=lambda j:profile(rows[j],n,hn,degree,mixed)
    def refresh():
        for j in np.unique(indices):
            if j not in features:features[j]=fn(j)
    refresh()
    samples=[np.einsum('iab,ab->i',features[j],x) for j,x in zip(indices,xs)]
    free=27*n
    print('start',len(features),len(samples),len(samples[0]),flush=True)
    for it in range(rounds):
        z,gap,weights=fit(np.array(samples),free)
        act=set(np.array(indices)[weights>1.e-9])
        np.savez(out+'.npz',rows=rows,X=xs,idx=indices,z=z,gap=gap,weights=weights)
        print(it,'active',len(act),'gap',gap,'cuts',len(samples),'time',time.perf_counter()-t,flush=True)
        if gap<1.e-7:return
        tests=0;bad=0;no=0;low=1.;lse=None
        def addrow(j,row,G):
            nonlocal bad,no,low,lse,tests
            M=np.einsum('t,tij->ij',z,G)
            O=Minors(row,level=level) if level>=3 else Order2(row,level=level)
            x=O.extreme(M)
            if x is None:return
            b=np.sum(M*x)
            if b<low:low=b;lse=row,np.linalg.eigvalsh(x)
            tests+=1
            if b>=gap*.94:return
            if b<0:bad+=1
            no+=1
            if j is None:
                j=len(rows)
                rows.append(row);features[j]=G
            samples.append(np.einsum('iab,ab->i',G,x))
            indices.append(j);xs.append(x)
        for j in sorted(act):
            addrow(j,rows[j],features[j])
        for row in ladder(geometry(count,seed+it)):
            addrow(None,row,profile(row,n,hn,degree,mixed))
        print('  tested',tests,'violations',bad,'new cuts',no,'low',low,'at',lse,flush=True)
        if bad==0 and it>=4:break
if __name__=="__main__":cut(*sys.argv[1:3],*map(int,sys.argv[3:]))
