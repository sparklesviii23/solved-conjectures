"""Weighted quartet and one exceptional exponent, coupled to the triples."""
from fit import *
import fit as engine,split,tag,graph as gp
def mapcol(col):return {(k,-1,a,b,x):w for (k,a,b,x),w in col.items()}
def drop(key,z,ex):
    k,t,a,b,x=key;m=(a,b,x)
    v={j:i for i,j in enumerate(j for j in gp.V if j!=z)}
    count=gp.occurs(m)[z];assert count<2 and k==0 and z!=0
    e=tuple(ex if j==t else 1 for j in v)
    if z==t:
        assert ex==0 and count==0
        yield e,0,collapse.convert(m,v)*6
        return
    yield e,0,collapse.convert(gp.contract(m,z) if count else m,v)*(3 if count else 9)
    for i,f in zip(v,[U,V,W]):
        yield add(e,f),0,collapse.convert(collapse.sub(m,z,i),v)*(-1)
def add4(d,inc,alpha,m,top):
    tag.init(4)
    h=int(os.getenv("EXD",2))
    ex=int(os.getenv("EX",0))
    assert not inc
    qgram=[(key,n,[mapcol(col) for col in cols]) for key,n,cols in split.gram(d,inc,alpha,m,top)]
    qgram+=list(tag.genblocks(h,ex,inc,alpha,m,top))
    ids=set(z for _,_,cols in qgram for col in cols for z in col)
    zero=[mapcol(col) for col in four.zeroes(2*d+1,inc)]
    zero+=list(tag.zeroes(h,True))
    row=set(ids).union(*(set(C) for C in zero))
    op=[]
    for k in sorted(row):
        for z in tag.contractable(k,ex):
            y=writefields(fields((e,i,H*(-1)) for e,i,H in drop(k,z,ex)))
            op.append(({k:1},y))
    print('four',d,len(qgram),len(row),len(zero),len(op),flush=True)
    return qgram,zero,op
engine.add4=add4
if __name__=='__main__':engine.fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
