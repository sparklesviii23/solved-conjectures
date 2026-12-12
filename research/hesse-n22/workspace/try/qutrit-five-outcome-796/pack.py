"""Convert numerical iterates into integer candidates. Only replay.py is trusted."""
from capac import *
import numpy as np
import gzip, json, math
from pathlib import Path
UNIT=10**16

def pack(name,lower,upper,out):
    os.environ.update(S=upper,LO=lower,MD='min2')
    raw=np.load(name+'.npz')
    z=[round(t*UNIT) for t in raw['z']]
    flat=iter(raw['x']*UNIT)
    table=[]; records=[]
    def group(d,base,nw):
        for mode,i,j in orbits(c):
            for k,g,t in blocks(d,mode=='R'):
                items=[[(-1 if a is None else 'XYZ'.index(a)),list(e)] for _,a,e in t]
                term=[k,[one,1-xx,1-x,1-y,det].index(g),items]
                if term not in table:table.append(term)
                b=table.index(term)
                n=len(items)
                ix=np.tril_indices(n)
                for w in range(base,base+nw):
                    m=np.empty((n,n))
                    m[ix]=[round(next(flat)) for _ in ix[0]]
                    lam=np.linalg.eigvalsh(m,UPLO='L')[0]
                    vals=[int(a)+((max(0,math.ceil(-lam))+n+1) if r==s else 0)
                          for a,r,s in zip(m[ix],*ix)]
                    records.append([mode,i,j,b,w,vals])
    group(8,0,9)
    scalars=[]
    for tests in [capblocks('min2'),ids('min2'),more('min2'),capop()]:
        for desc,n,cols in tests:
            assert n==1
            scalars.append(max(0,round(next(flat))))
    group(6,9,5+int(Q(lower)>2 or Q(upper)<2))
    assert next(flat,None) is None
    data=[UNIT,lower,upper,z,scalars,table,records]
    print(name,lower,upper,len(table),len(records),len(scalars),z[-1]/UNIT)
    Path(out+'.json.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))

if __name__=='__main__':
    if len(sys.argv)>1:pack(*sys.argv[1:])
    else:
        pack('b190','1.55','1.9','cert1')
        pack('b210','1.9','2.1','cert2')
        pack('b220','2.1','2.2','cert3')
        pack('b23','2.2','2.3','cert4')
        pack('b24','2.3','2.4','cert5')
        pack('b25','2.4','2.5','cert6')
        pack('b255','2.5','2.55','cert7')
        pack('b260','2.55','2.6','cert8')
        pack('b263','2.6','2.63','cert9')
