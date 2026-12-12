"""Initial six-label fitted SOS in the full orbit of the weighted columns."""
import spherical,fit,pool,sdp,solver,quartic
from words import *
import sys,time,numpy as np
from collections import defaultdict
def templates(n,k,d,charge):
    # d is the maximum total degree of one generator in w and w*.
    N0=range(n)
    ed=list(itertools.product(N0,repeat=2))
    rows=defaultdict(list)
    for kind in k:
        v={'s':0,'v':1,'n':2}[kind]
        if v>d:continue
        targets=[None] if kind=='s' else (list(N0) if kind=='v' else list(itertools.combinations(N0,2)))
        for j in range((d-v)//2+1):
            for x in itertools.combinations_with_replacement(ed,j):
                base=[0]*n
                for a,b in x:base[a]-=1;base[b]+=1
                for i in targets:
                    c=base.copy()
                    if kind=='v':c[i]+=1
                    if kind=='n':c[i[0]]-=1;c[i[1]]-=1
                    if sum(abs(t) for t in c)>charge:continue
                    rows[kind,tuple(c)].append((i,x))
    return rows
def reps(n,d,mode,charge,minlen):
    sym={'S':1,'R':2,'B':2,'T':3}[mode]
    if n<sym:return
    g=templates(n,'s' if mode=='R' else 'svn',d,charge)
    for (kind,c),rows in g.items():
        if mode=='T' and c[1]<c[2]:continue
        if tuple(sorted(c[sym:],reverse=True))!=c[sym:]:continue
        if len(rows)<minlen:continue
        yield kind,c,rows
def raw_blocks(n,d,alpha,mode,charge=2,minlen=1):
    for k,c,rows in reps(n,d,mode,charge,minlen):
        cols=[]
        for i,u in enumerate(rows):
            for j,v in enumerate(rows[:i+1]):
                cols.append(scatter(k,u,v,mode,alpha,1 if i==j else 2))
        yield (mode,k,c),len(rows),cols
def blocks(n,d,al):
    if os.getenv('OBJECT','1')=='1':
        yield ('target',),0,[image(0,canon(-1,-1,[(0,0)]))]
    else:yield ('target',),0,[image(0,I)]
    for mode in os.getenv('MODES','TBSR'):
        yield from raw_blocks(n,d,al,mode,int(os.getenv('CHARGE',2)),int(os.getenv('MINLEN',1)))
def count(n,d):
    for mode in os.getenv('MODES','TBSR'):
        sizes=[len(rows) for k,c,rows in reps(n,d,mode,int(os.getenv("CHARGE",2)),1)]
        print(n,d,mode,len(sizes),max(sizes),sum(s*(s+1)//2 for s in sizes),sorted(sizes,reverse=True)[:12])
def run(n,d):
    v=Q(os.getenv("VIS",".79313"))
    P=sdp.wt.info(blocks(n,d,(1-v)/3))
    solver.solve([P],int(os.getenv('IT',45)),float(os.getenv('TOL',2.e-8)))
if __name__=="__main__":
    {'count':count,'run':run}[sys.argv[1]](*map(int,sys.argv[2:4]))
