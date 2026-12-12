"""Export six bounded-weight contact data. Optional discovery only."""
import gzip,json,sys,os
import numpy as np
from itertools import product,combinations
import window,fit as q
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
    eng=window.setup()
    for e in [q.U4,q.U3,q.U3V,q.U2V2]:
        if e not in E:E.append(e)
    L=2**45
    f=np.load(src)
    z=iter(map(int,np.rint(f['z']*L)))
    x=f['x'];p=0
    data=dict(v=v,contacts=6,scale=L,box=[[x.numerator,x.denominator] for x in (F(os.environ["LO"]),F(os.environ["HI"]))])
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
    assert len(data['z'])==147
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
    T=[]
    for pat,col in window.spec():
        f=[(j+1)*s for j,ab in enumerate(pat) for s,h in zip((1,-1),ab) for _ in range(h)]
        for mode,i,j in orbits(col):
            for sub,rows in small(a,mode):
                T.append([mode,i,j,f,sub,rows,read(rows)])
    for e,indices in [(UVW,[0]),(UV,[0,2]),(U,[0,1]),(ZERO,[0])]:
        for i in indices:
            for sub,rows in small(b,'P'):
                f=[l+1 for l,m in enumerate(e) for _ in range(m)]
                T.append(['P',i,0,f,sub,rows,read(rows)])
    data['triples']=T
    H=[]
    if os.getenv('ANG'):
        for (mode,m,k,i),_ in spherical.blocks2():
            if i>=2:continue
            rows=[(0,j) for j in range(2)]
            H.append([mode,m,k,i,rows,read(rows)])
    data['harmonic']=H
    assert p==len(x),(p,len(x))
    for k in ('triples','quartets','kernels','harmonic','zeros','transfer'):print(k,len(data[k]))
    with open(path,'wb') as f:f.write(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':export(*sys.argv[1:4],*map(int,sys.argv[4:]))
