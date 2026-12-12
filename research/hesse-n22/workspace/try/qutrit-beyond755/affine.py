"""Matrix squares with a free pair term and a sum over completions."""
import os,sys,fit,four,split,kernels,collapse,minors
os.environ.update(UNIT='2',MINORS='1',KER='SBR',KINDS='TBS')
def lists(d):
    for kind in 'SBR':
        for k in (['sca'] if kind=='R' else ['col','nor','sca']):
            for e,gen in kernels.sample_groups(k,d,2,[0,1]):
                rows=[(None,g) for g in gen]
                if not e:
                    for a,x in gen:
                        if 2 in a or any(2 in divmod(h,4) for h in x):continue
                        for z in [(0,0),(1,0),(0,1)]:
                            rows.append((z,(a,x)))
                yield kind,k,e,rows
def local(C,ex,kind,m,w,al):
    def one(j,g,z):
        a,b,c=ex
        if j:a,b=b,a;g=four.perm(g,(1,0,2,3))
        if 0 not in g[:2]:four.push(C,(4+a+4*b+16*c,*min(g,four.conj(g))),z)
    h,r=four.tracer(m)
    if kind=='S':one(0,m,w)
    if kind=='B':
        one(0,h,w*r*(1-2*al));one(0,m,-w)
        one(1,m,w);one(1,h,-w*r*al)
    if kind=='R':one(0,m,w);one(1,m,-w*al/(1-2*al))
def generators(d,al,low,hi):
    for kind,k,e,gen in lists(d):
        cols=[]
        for j,(a,b) in enumerate(gen):
            for i,(l,c) in enumerate(gen[:j+1]):
                C={};f=1+(i!=j)
                if a is not None:
                    r,s=l or (0,0)
                    ex=(1+a[0]+r,1+a[1]+s,int(l is None))
                    for sign,g in four.pair(k,b,c):
                        local(C,ex,kind,g,f*sign/(1 if l is None else 7),al)
                else:
                    for s,m in four.pair(k,b,c):
                        if e:local(C,(1,1,1),kind,m,s*f,al)
                        local(C,(1,1,2),kind,m,s*f*(-1/3 if e else 1),al)
                    for s,(a0,a1,x) in four.pair(k,b,kernels.other(c)):
                        m=four.mon(a0,a1,x+four.eg(2,3) if e else x)
                        four.occurs(m)
                        four.emit(C,kind,m,s*f*(-1/3 if e else 1),al,low,hi)
                cols.append(C)
        yield (kind,k,e),len(gen),cols
def image(k):
    t,a,b,x=k
    ex=tuple((t-4)//(4**j)%4 for j in range(3))
    return ex,0,collapse.convert((a,b,x),[0,1,2])*(-1)
def grams(d,inc,alpha,m,top):
    yield from minors.gm(d,inc,alpha,m,top)
    yield from generators(d,alpha,m,top)
old=fit.add4
def augmented(d,inc,alpha,m,top):
    gram,zero,op=old(d,inc,alpha,m,top)
    tags=sorted(set(z for _,_,cols in gram for col in cols for z in col if z[0]>=4))
    print('extra rows',len(tags),flush=True)
    for k in tags:
        op.append(({k:1},fit.writefields(fit.fields([image(k)]))))
    return gram,zero,op
four.qgram=grams
fit.add4=augmented
if __name__=='__main__':fit.fit(4,0,float(sys.argv[1]),.4,12,10,6)
