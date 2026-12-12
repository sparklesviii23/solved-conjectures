from extra import *
import extra, four, collapse
from time import perf_counter as clock
def add4(d,inc,alpha,m,top):
    gram=list(four.qgram(d,inc,alpha,m,top))
    ids=set(z for _,_,cols in gram for col in cols for z in col)
    zero=list(four.zeroes(2*d+1,inc))
    row=set(ids).union(*(set(C) for C in zero))
    op=[]
    for h in sorted(row):
        for z in four.usable(h,inc):
            y=writefields(fields((e,i,H*(-1)) for e,i,H in collapse.contract(h,z)))
            op.append(({h:1},y))
    print('four',d,len(gram),len(row),len(zero),len(op),flush=True)
    return gram,zero,op
def joint(d,inc,alpha,m,top,a,b,c,k=2):
    for e in (U4,U3,U3V,U2V2):
        if e not in E:E.append(e)
    t0=clock()
    gram,zero,op=add4(d,inc,alpha,m,top)
    k4=len(op)+len(zero)
    def three():
        for i,col in enumerate(zero):yield ('zero',i),0,[{}]
        for i,(h,col) in enumerate(op):yield ('four',i),0,[col]
        fun=extra.search if inc else quartic.gram
        yield from fun(2,inc,alpha,m,a,b,c,k)
    B=wt.info(three())
    def fourfold():
        for i,col in enumerate(zero):yield ('zero',i),0,[col]
        for i,(h,col) in enumerate(op):yield ('four',i),0,[h]
        for i in range(B[0].shape[1]-k4):yield ('three',i),0,[{}]
        yield from gram
    A=wt.info(fourfold())
    print('ready',clock()-t0,flush=True)
    return A,B
def fit(d,inc,v,m,a,b,c):
    al=(1-v)/3
    top=float(os.getenv('TOP',1))*(1/al-2)
    P=joint(d,inc,al,m,top,a,b,c)
    solver.solve(P,int(os.getenv("IT",80)),float(os.getenv('TOL',1.e-8)))
if __name__=='__main__':fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
