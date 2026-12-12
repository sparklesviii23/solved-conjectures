"""Convert numerical iterates to candidate integer data. Run with the search environment."""
from marked import *
import math,json,gzip
from pathlib import Path
unit0=10**15
def zero_inputs(d):
    # Underlying determinants in the order of four.rels.
    codes=[]
    for r in itertools.combinations(range(4),3):
        for c in itertools.combinations(range(4),3):
            y=tuple((i in r)-(i in c) for i in range(4))
            for x,ch in four.mons(d-3):
                if ch==y:codes.append([r,c,x])
    for x,ch in four.mons(d-4):
        if not any(ch):codes.append([four.V4,four.V4,x])
    seen=set()
    for data,(name,M) in zip(codes,four.rels(d),strict=True):
        for k in ([0,1] if name=='K' else [0,1,2]):
            for t in (0,1,2,3,N-1):
                C={}
                for c,W in M:push(C,red(k,pad((1,)*4),decode(W),t),c)
                if not C:continue
                n=tuple(sorted(C.items()));u=tuple((key,-w) for key,w in n)
                if n in seen or u in seen:continue
                seen.add(n)
                yield [k,t,*data]
def items(d,D):
    for mode,key,g in four.blocks4(d,0):
        if mode not in env('QTYPES','TBSR'):continue
        for t in dict(T=(0,1,3,N-1),B=(0,1,2,N-1),S=(0,1,N-1),R=(0,1,2,N-1))[mode]:
            if len(g)>=int(env('QMIN',1)):yield mode,0,1,t,None,(),g
    md=env('MD','1')
    for t,col in [(2,(0,0,1)),(N-1,(0,0,0))]:
        for mode,i,j in alg.orbits(col):
            F=facs(t,i,j,md)
            if mode not in env('TYPES','TBSR'):continue
            groups=dict()
            for sb in [(),(0,1),(0,2),(1,2),(0,1,2)]:
                g=alg.one
                if len(sb)==2:g=1-alg.G[sb]*alg.G[sb[::-1]]
                if len(sb)==3:g=alg.det
                groups[tuple(sorted(g.items()))]=sb
            for key,poly,rows in alg.blocks(D,mode=='R'):
                if len(rows)<int(env("MIN",1)):continue
                g=[]
                for _,a0,exp in rows:
                    x=tuple(v for v,h in zip((1,4,6,9,8,2),exp) for _ in range(h))
                    v='XYZ'.index(a0) if a0 else -1
                    sym=() if v==-1 else ((v,) if key=='vec' else ((v+1)%3,(v+2)%3))
                    g.append((sym,x))
                for w in F:
                    vals=[[e[:3],str(c)] for e,c in sorted(w.items()) if c]
                    yield mode,i,j,t,vals,groups[tuple(sorted(poly.items()))],g
    for mode in env('MINORS','TBS'):
        for sub in itertools.chain(itertools.combinations(range(4),2),itertools.combinations(range(4),3)):
            for t in dict(T=(0,1,3,N-1),B=(0,1,2,N-1),S=(0,1,N-1),R=(0,1,2,N-1))[mode]:
                allowed=dict(T=(1,2),B=(2,3),S=(1,2,3),R=(2,3))[mode]
                allowed=[i for i in allowed if i!=t]
                if [j for j in sub if j in allowed]!=allowed[:sum(j in allowed for j in sub)]:continue
                for k in ('col','nor'):
                    for g in four.generator(k,d-(len(sub)+1)//2):
                        if len(g)>=int(env('QMIN',1)):yield mode,0,1,t,None,sub,g
def make(name,out,d=3,D=6):
    assert not fix and not env('OBJECT')
    v=np.load(name+'.npz')
    z=[round(t*unit0) for t in v['z']]
    flat=iter(v['x']*unit0)
    zeros=list(zero_inputs(2*d+1))
    assert len(zeros)==len(z)-1
    vectors=[];polys=[None];blocks=[]
    for mode,i,j,t,f,sb,rows in items(d,D):
        if rows not in vectors:vectors.append(rows)
        if f not in polys:polys.append(f)
        n=len(rows)
        ix=np.tril_indices(n)
        mat=np.empty((n,n));mat[ix]=[round(next(flat)) for _ in ix[0]]
        lam=np.linalg.eigvalsh(mat,UPLO='L')[0]
        shift=max(0,math.ceil(-lam))+2*n+1
        vals=[int(m)+(shift if r==s else 0) for m,r,s in zip(mat[ix],*ix)]
        blocks.append([mode,i,j,t,polys.index(f),sb,vectors.index(rows),vals])
    assert next(flat,None) is None
    data=[unit0,str(K),str(A),str(L),str(B),z,zeros,vectors,polys,blocks]
    print('target',z[-1]/unit0,'levels',K,A,L,B,'blocks',len(blocks))
    Path(out+'.json.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=="__main__":make(*sys.argv[1:3])
