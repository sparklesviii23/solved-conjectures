"""Export six bounded-weight contact data. Optional discovery only."""
import gzip,json,sys,os
import numpy as np
from itertools import product,combinations
import bands,fit as q
from moment3 import *
import minors,four,split,kernels,pool,spherical
def small(d,mode):
    geom={tuple(sorted(g.items())):sub for sub,g in [((),one),((0,1,2),det)]+[
         ((i,j),one-G[i,j]*G[j,i]) for i,j in combinations(base,2)]}
    edges=(1,4,6,9,8,2)
    for kind,g,rows in blocks(d,mode=='R'):
        sub=geom[tuple(sorted(g.items()))]
        tr=[]
        for _,a,x in rows:
            exp=[t for t,h in zip(edges,x) for _ in range(h)]
            if a is None:vec=()
            else:
                v='XYZ'.index(a)
                vec=(v,) if kind=='vec' else ((v+1)%3,(v+2)%3)
            tr.append([[],vec,exp])
        yield sub,tr
def identities(d):
    m=2*d+1
    for a,b in product(combinations(range(4),3),repeat=2):
        charge=tuple((i in a)-(i in b) for i in range(4))
        for x,t in four.mons(m-3):
            if t==charge:yield a,b,x
    for x,t in four.mons(m-4):
        if not any(t):yield four.V4,four.V4,x
def zeros(it,d):
    seen=set()
    for (a,b,x),(name,L) in zip(identities(d),four.rels(2*d+1),strict=True):
        for k in range(2 if len(a)==3 else 3):
            C={}
            for s,M in L:four.push(C,four.canon(k,M),s)
            if not C:continue
            u=tuple(sorted(C.items()));v=tuple((q,-z) for q,z in u)
            if u in seen or v in seen:continue
            seen.add(u)
            yield [k,a,b,x,next(it)]
def export(src,path,v,d,a,b,c):
    os.environ.update(UNIT='2',MINORS='1',KER='SBR',KINDS='TBS')
    eng=bands.init()
    for e in [q.U4,q.U3,q.U3V,q.U2V2]:
        if e not in E:E.append(e)
    L=2**45
    f=np.load(src)
    z=iter(map(int,np.rint(f['z']*L)))
    x=f['x'];p=0
    data=dict(v=v,contacts=bands.N,scale=L,box=[[x.numerator,x.denominator] for x in bands.endpoints()])
    def read(g):
        nonlocal p
        n=len(g);tr=np.tril_indices(n)
        A=np.zeros((n,n));t=p+n*(n+1)//2;A[tr]=x[p:t];p=t
        A+=np.tril(A,-1).T
        w,u=np.linalg.eigh(A)
        A=(u*w.clip(0))@u.T
        return list(map(int,np.rint(A*L+np.eye(n)*(n+1))[tr]))
    gr,zero,op=eng.add4(d,0,float((1-F(v))/3),.4,10.)
    data['zeros']=list(zeros(z,d))
    assert len(data['zeros'])==len(zero)
    tx=[]
    for col,_ in op:
        ((k,i,j,e),coeff),=col.items()
        assert coeff==1
        val=next(z)
        if k in [4,5]:continue
        if k==0:
            # Consecutive transfers from the same key use the listed slots in order.
            if not tx or tx[-1][:4]!=[k,i,j,e]:it=iter(four.usable((k,i,j,e),0))
            slot=next(it)
        else:
            assert k in [1,2];slot=3
        tx.append([k,i,j,e,slot,val])
    data['transfer']=tx
    data['z']=list(z)
    assert len(data['z'])==290
    assert data['z'][-1]>0
    Q=[]
    for mode,k,rows in split.pieces(d,0):
        Q.append([mode,(),rows,read(rows)])
    for mode in 'TBS':
        for sub,fac in minors.factors(mode,(2,3)):
            for k,rows in minors.extra(mode,d,sub,1):
                Q.append([mode,sub,[[(1,t)] for t in rows],read(rows)])
    K=[]
    for mode in 'SBR':
        for k in (['sca'] if mode=='R' else ['col','nor','sca']):
            for e,rows in kernels.sample_groups(k,d,2,[0,1]):
                K.append([mode,e,rows,read(rows)])
    assert len(gr)==len(Q)+len(K)
    data['quartets']=Q;data['kernels']=K

    from verify3 import schemes
    from verify4 import more_specs
    from collections import defaultdict
    def fact(tags):
        acc={ZERO:1}
        for t in tags:
            ne=defaultdict(int)
            for e,h in acc.items():
                ee=add(e,(U,V,W)[abs(t)-1])
                ne[ee]+=h if t>0 else -h
                if t<0:ne[e]+=3*h
            acc=ne
        return tuple(sorted((v,k) for k,v in acc.items() if v))
    fac={fact(t):t for r in range(5) for t in product((1,2,3,-1,-2,-3),repeat=r) if tuple(sorted(t))==t}
    def items():
        for col,co,poly,D in schemes(a,b,c,2):
            for mode,i,j in orbits(col):
                yield mode,i,j,fac[tuple(sorted(co))],poly,D
        for e,indices in [(U,[0,1]),(UV,[0,2])]:
            for i in indices:yield 'P',i,0,fac[((1,e),)],[ZERO],c
        for col,co,poly,D in more_specs(a,b,c,int(os.getenv('SIDE',c))):
            for mode,i,j in orbits(col):
                yield mode,i,j,fac[tuple(sorted(co))],poly,D
        for e,indices in [(UU,[0,1]),(UUV,[0,1,2]),(UVW,[0])]:
            for i in indices:yield 'P',i,0,fac[((1,e),)],[ZERO],c
    T=[]
    for mode,i,j,tags,poly,D in items():
        for sub,rows in small(D,mode):
            total=[[[l+1 for l,m in enumerate(e) for _ in range(m)],col,g] for e in poly for _,col,g in rows]
            T.append([mode,i,j,tags,sub,total,read(total)])
    data['triples']=T
    H=[]
    if os.getenv('ANG'):
        for (mode,m,k,i),rows in spherical.blocks2():
            H.append([mode,m,k,i,rows,read(rows)])
    data['harmonic']=H
    data['pair']=[[sign,e,i,j,('s','y','n').index(md),*read([1])] for sign,h,e,i,j,md in bands.factors(int(os.getenv('RAD','4')))]
    S=[]
    for md,powers in bands.residuals():
        for e,inds in [(ZERO,[0]),(U,[0,1]),(UV,[0,2])]:
            for i in inds:
                for sub,rows in small(6,'R'):
                    S.append([int(md=='M'),e,i,sub,rows,read(rows)])
    data['variance']=S
    assert p==len(x),(p,len(x))
    for k in ('triples','quartets','kernels','harmonic','zeros','transfer','pair','variance'):print(k,len(data[k]))
    with open(path,'wb') as f:f.write(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':export(*sys.argv[1:4],*map(int,sys.argv[4:]))
