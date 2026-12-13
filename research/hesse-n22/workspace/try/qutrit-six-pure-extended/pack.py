"""Convert numerical iterates into integer candidates. Only replay.py is trusted."""
from cost_kernel import *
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
    def group(d,base,nw,extra=False):
        for mode,i,j in orbits(c):
            if extra and mode not in env("TYPES","SBR"):continue
            for k,g,t in blocks(d,mode=='R'):
                items=[[(-1 if a is None else 'XYZ'.index(a)),list(e)] for _,a,e in t]
                if extra:
                    weights=[(0,0),(1,0),(0,1),(1,1)][:int(env("NUM",4))]
                    items=[[a,e+list(j)] for j in weights for a,e in items]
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
    geomdeg=int(env("TENSOR",0))
    if not geomdeg:group(8,0,9)
    scalars=[]
    for tests in [capblocks('min2'),ids('min2'),more('min2'),capop()]:
        for desc,n,cols in tests:
            assert n==1
            scalars.append(max(0,round(next(flat))))
    group(int(env('LOC','4')) if geomdeg else 6,9,5+int(Q(lower)>3 or Q(upper)<2))
    harm=[]
    kind=int(env("COST",0))
    for _,n,_ in (coupling(Q(20687,300000)) if kind else extra()):
        ix=np.tril_indices(n)
        m=np.empty((n,n))
        m[ix]=[round(next(flat)) for _ in ix[0]]
        lam=np.linalg.eigvalsh(m,UPLO='L')[0]
        harm.append([int(a)+((max(0,math.ceil(-lam))+n+1) if r==s else 0)
                   for a,r,s in zip(m[ix],*ix)])
    if kind==2:
        assert not int(env("MATRIX",0)) and not env("SLO") and not env("SBOUND")
        group(int(env('HS',6)),24,1,True)
    if geomdeg:
        assert Q(env("MIN",".1295"))==Q('.1295') and Q(env("MAX","1"))==1
        for j in range(3):
            for i in range(j+1):
                group(geomdeg,15+3*i+j,1)
                if i!=j:group(geomdeg,15+3*j+i,1)
    assert next(flat,None) is None
    data=[UNIT,lower,upper,z,scalars,table,records,harm,[kind,RNG]]
    print(name,lower,upper,len(table),len(records),len(scalars),z[-1]/UNIT)
    Path(out+'.json.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))

if __name__=='__main__':
    pack(*sys.argv[1:])
