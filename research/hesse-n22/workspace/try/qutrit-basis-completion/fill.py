"""Independent PSD and scalar slacks for the sum and traces of a ternary assignment."""
import spherical,fit,pool,sdp,solver,quartic
from moment3 import *
import os,sys
def column(e,md,mark,N,al,mu):
    out={}
    for u,r in mapto(e):
        m=r[mark]
        H=N.perm(r)
        X=H if md=='N' else H*(-1 if m==0 else 0)
        for k,g in polynomials(X):
            for mon,z in g.items():
                key=(u,0,0,k,mon)
                out[key]=out.get(key,0)+z
        if md=='E':
            assert not H.B
            for i in [1,2]:
                for mon,z in H.c.items():
                    key=(u,0,1,i,mon)
                    out[key]=out.get(key,0)+z*((m==i)-(m==0))
        for i in base:
            if md=='E' and i!=m:continue
            Y=H*(mu if md=='N' else 1-mu-al)
            for k,g in polynomials(Y,i):
                for mon,z in g.items():
                    key=(u,0,2+i,k,mon)
                    out[key]=out.get(key,0)+z
    return {k:z for k,z in out.items() if z}
def extras(e,d,al,mu):
    marks=[i for md,i,j in orbits(e) if md=='S']
    for md in ['N','E']:
        for i in marks if md=='E' else [0]:
            for idx,n,ops in sdp.wt.raw(d,md=='E'):
                yield (md,e,i,idx),n,[column(e,md,i,H,al,mu) for H in ops]
original=quartic.gram
def gram(D,inc,alpha,m,a,b,c,k=0):
    yield from original(D,inc,alpha,m,a,b,c,k)
    if os.getenv('ANG'):yield from spherical.gram()
    mu=float(os.getenv('MU',.5))
    for e,d in [(UVW,a),(UV,b),(U,b),(ZERO,b),(UU,c),((2,1,1),c)]:
        yield from extras(e,d,alpha,mu)
if __name__=='__main__':
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    quartic.gram=gram
    v,d,a,b,c=sys.argv[1:]
    pool.setup().fit(int(d),0,float(v),.4,int(a),int(b),int(c))
