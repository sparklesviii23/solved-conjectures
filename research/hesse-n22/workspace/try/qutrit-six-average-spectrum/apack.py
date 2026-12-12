import pool, kernels, spherical
import fitavg
from verifyk import *
os.environ.update(UNIT='2',MINORS='1',KER='SBR',KINDS='TBS')
pool.setup()
import numpy as np
def pack(src,path,d,inc,v,m,a,b,c,scale=2**45):
    f=np.load(src)
    z=list(map(int,np.rint(f['z']*scale)));x=f['x']
    assert z[-1]>0
    data=dict(contacts=spherical.N,dims=[2,inc,a,b,c,2],lo=str(m),v=str(F(str(v))),scale=scale,four=d,binary=int(os.getenv("B4",d)),side=int(os.getenv("SIDE",6)))
    if os.getenv('TOP'):data['hi']=os.getenv('TOP')
    _,_,alpha,lo,hi=config(data)
    p=0
    def read(sizes):
        total=[]
        nonlocal p
        for n in sizes:
            tr=np.tril_indices(n)
            A0=np.zeros((n,n));q=p+n*(n+1)//2;A0[tr]=x[p:q];p=q
            A0=A0+np.tril(A0,-1).T
            w,u=np.linalg.eigh(A0)
            A0=(u*w.clip(0))@u.T
            total.extend(map(int,np.rint(A0*scale+np.eye(n)*(n+1))[tr]))
        return total
    data['gram4']=read(len(g) for k,h,g in split.pieces(d,inc))
    data['minor']=read(len(g) for k,h,f,g in minor_lists(d))
    data['kernel']=read(len(g) for k,h,e,g in kernel_lists(d))
    data['gram']=read(sizes3(data))
    data['harmonic']=[[mode,m,k,i,rows,read([len(rows)])] for (mode,m,k,i),rows in spherical.blocks2()]
    def extras():
        for key,n,cols in fitavg.orig(2,0,float(alpha),float(lo),a,b,c,2):
            if n>0 and key[1]=='S':yield n
    for e in (fitavg.quartic.U4,fitavg.quartic.U3,fitavg.quartic.U3V,fitavg.quartic.U2V2):
        if e not in fitavg.E:fitavg.E.append(e)
    data['hgram']=read(extras())
    rad=int(os.getenv("RAD",2))
    data['average']=read(1 for _ in fitavg.factors(rad))
    data['rad']=rad
    data['cap']=[fitavg.CAP.numerator,fitavg.CAP.denominator]
    assert p==len(x)
    gram=list(four.qgram(d,inc,float(alpha),float(lo),float(hi)))
    row=set(h for _,_,cols in gram for col in cols for h in col)
    zero=list(four.zeroes(2*d+1,inc))
    row.update(k for col in zero for k in col)
    data['zero']=z[:len(zero)];it=iter(z[len(zero):])
    data['transfer']=[[k,a,b,list(x),j,next(it)] for (k,a,b,x) in sorted(row) for j in four.usable((k,a,b,x),inc)]
    for _ in sorted(h for h in row if h[0] in (4,5)):next(it)
    data['transfer'].extend([[k,a,b,list(x),3,next(it)] for (k,a,b,x) in sorted(row) if pool.additional((k,a,b,x))])
    data['hz']=[next(it) for _ in range(289)]
    data['z']=list(it)
    assert len(data['z'])==(437 if inc else 290)
    with gzip.open(path,'wt') as f:json.dump(data,f,separators=(',',':'))
    print("full transfer count",len(data["transfer"]), "raw objective",data["z"][-1]/scale)
if __name__=='__main__':pack(*sys.argv[1:3],*map(int,sys.argv[3:5]),*map(float,sys.argv[5:7]),*map(int,sys.argv[7:]))
