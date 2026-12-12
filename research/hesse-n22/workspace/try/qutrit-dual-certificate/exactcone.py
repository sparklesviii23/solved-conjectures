"""Assemble the p and f cone pencils over Q in unscaled matrix coordinates.
 Each free column becomes an integer row acting on the dual. Each Gram
 column becomes a lower triangle entry times the positive scale listed in
 scales. The full triple layer is common to both experiments.
"""
import os,sys,json,math,inspect,time
from pathlib import Path
from array import array
from fractions import Fraction as F
import numpy as np
from scipy import sparse
import pairspin,kernels,fit,five,spherical,quartic
from moments import freeze
A=F(59,750)
def exact():
    # Evaluate the finite sums with rational coefficients throughout.
    for mod,fun,items in [(pairspin,'make',[('float(c)','c'),('-1/3','F(-1,3)')]),
            (kernels,'generators',[('-1/3','F(-1,3)')]),
            (five.G,'qgram',[('s*(1+','F(s)*(1+')])]:
        src=inspect.getsource(getattr(mod,fun))
        for a,b in items:
            assert a in src
            src=src.replace(a,b)
        exec(src,vars(mod))
def atoms(tag):
    exact()
    assert tag in ['f','p']
    if tag=='f':
        spherical.setup();five.prep()
        g5,z5,o5=five.five(5,3,A)
    else:
        pairspin.setup()
        g5=z5=o5=[]
    for e in [fit.U4,fit.U3,fit.U3V,fit.U2V2]:
        if e not in fit.E:fit.E.append(e)
    g4,z4,o4=fit.add4(4,0,A,F(2,5),1/A-2)
    g3=quartic.gram(2,0,A,F(2,5),12,10,6,2)
    free=[]
    for k in z5:free.append(({}, {},k))
    for k,t,p in o5:free.append((p,t,k))
    for k in z4:free.append(({},k,{}))
    for k,p in o4:free.append((p,k,{}))
    for name,n,c in g3:
        if n:break
        assert len(c)==1
        free.append((c[0],{},{}))
    assert len(free)=={'p':2766,'f':2967}[tag]
    def trio():
        yield name,n,c
        yield from g3
    return free,[(3,trio()),(4,g4),(5,g5)]
def fromrows(rows,colcount):
    ind=array('i');vals=array('q');ptr=array('i',[0])
    for row in rows:
        for i,z in row:
            if z:
                assert isinstance(z,int),type(z)
                ind.append(i);vals.append(z)
        ptr.append(len(ind))
    return sparse.csr_matrix((np.asarray(vals),np.asarray(ind),np.asarray(ptr)),shape=(len(ptr)-1,colcount()))
def integer(v,d):
    assert isinstance(v,(int,F)),(v,type(v))
    q,r=divmod(d,v.denominator)
    assert not r
    return q*v.numerator
def setup(tag,shared=False):
    start=time.monotonic()
    free,gm=atoms(tag)
    allkeys={}
    for layer,seq in gm:
        if layer==5 and tag=='p':continue
        name=tag+str(layer)
        if shared and layer==3:
            info=json.load(open("p3.json"))
            ix={freeze(k):i for i,k in enumerate(info['keys'])}
            for h in free:
                for k,v in h[0].items():
                    if v:ix.setdefault(k,len(ix))
            info["keys"]=list(ix)
            if tag=="f":json.dump(info,open("f3.json","w"))
            allkeys[3]=ix
            continue
        ix={};allkeys[layer]=ix
        def put(k):return ix.setdefault(k,len(ix))
        scales=[];sizes=[];block=[]
        def rows():
            for z,(k,n,cols) in enumerate(seq):
                assert n and len(cols)==n*(n+1)//2
                d=1
                for c in cols:
                    for b in c.values():
                        if b and type(b)!=int:
                            assert isinstance(b,F),(z,k,type(b),b)
                            d=math.lcm(d,b.denominator)
                scales.append(2*d);sizes.append(n);block.append(k)
                h=0
                for i in range(n):
                    for j in range(i+1):
                        m=d if i!=j else 2*d
                        yield [(put(t),integer(b,m)) for t,b in cols[h].items() if b]
                        h+=1
                if z%500==0:print(name,z,k,n,d,len(ix),round(time.monotonic()-start,1),flush=True)
        M=fromrows(rows(),lambda:len(ix))
        for p in free:
            for k,b in p[layer-3].items():
                if b:put(k)
        M.resize(M.shape[0],len(ix))
        print("pencil",name,M.shape,M.nnz,len(sizes),max(scales),max(abs(M.data)),flush=True)
        sparse.save_npz(name+'.npz',M,compressed=False)
        json.dump(dict(keys=list(ix),names=block,sizes=sizes,scales=scales),open(name+'.json','w'))
    offsets=[0,len(allkeys[3]),len(allkeys[3])+len(allkeys[4])]
    d0=[]
    def cr():
        for p in free:
            d=1
            for c in p:
                for v in c.values():
                    if v:d=math.lcm(d,v.denominator)
            d0.append(d)
            yield [(allkeys[j+3][k]+offsets[j],integer(v,d)) for j,c in enumerate(p) for k,v in c.items() if v]
    T=fromrows(cr(),lambda:sum(map(len,allkeys.values())))
    sparse.save_npz(tag+'c.npz',T)
    print("equalities",T.shape,T.nnz,"rhs",d0[-1],time.monotonic()-start,flush=True)
    json.dump(d0,open(tag+'c.json','w'))
if __name__=="__main__":setup(sys.argv[1],len(sys.argv)>2)
