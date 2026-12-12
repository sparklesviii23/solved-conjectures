"""Average the ternary tests over all choices of the spare contact before balancing."""
import os,sys
import fit,kernels,collapse,four,split,minors
from moment3 import *
def additional(key):
    k,a,b,x=key
    return k in (1,2) and four.occurs((a,b,x))[3]<2
def connect(key):
    k,a,b,x=key
    out={e:box() for e in E}
    for e,i,H in collapse.contract(key,3):
        if k==1:H=H-I*(H.tr()*F(1,3))
        else:
            assert k==2 and not H.B
            H=H*F(1,9)
        for u,r in mapto(e):
            T=out[u][0][0]
            T[r[0]]=T[r[0]]-H.perm(r)
    return writefields(out)
def setup():
    engine=kernels.setup()
    old=engine.add4
    def add(d,inc,alpha,m,top):
        gram,zero,op=old(d,inc,alpha,m,top)
        row=set(z for _,_,cols in gram for col in cols for z in col).union(*(set(C) for C in zero))
        transfer=[({h:1},connect(h)) for h in sorted(row) if additional(h)]
        print('pooled',len(transfer),flush=True)
        return gram,zero,op+transfer
    engine.add4=add
    return engine
if __name__=='__main__':
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    engine=setup()
    engine.fit(4,0,float(sys.argv[1]),.4,*map(int,sys.argv[2:5] or (12,10,6)))
