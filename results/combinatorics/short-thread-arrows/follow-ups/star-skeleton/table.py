"""Generate exact finite rooted-branch move table; tree represented by (status, sorted child trees)."""
import functools,itertools,collections
from pathlib import Path
wdir=Path(__file__).parent
memo=functools.cache
def node(s,cc=()): return (s,tuple(sorted(cc)))
tip=node(3)
def path(n,end=tip):
    for _ in range(n-1):end=node(0,[end])
    return end
def nedge(a):return 1+sum(map(nedge,a[1]))
arms=[path(i) for i in [1,2,3]]+[path(i,node(0,[path(a),path(b)])) for i in [1,2] for a,b in [(1,2),(1,3),(2,3)]]
def flip(s):return [0,2,1,3][s]
@memo
def dual(a):return node(flip(a[0]),[dual(x) for x in a[1]])
def mex(it):
   opts=set(it); i=0
   while i in opts:i+=1
   return i
def xor(it):return functools.reduce(int.__xor__,it,0)
def construct(s,children):
    # with a parent still attached, a newly free vertex splits into a free tip and free-root children
    if s==3: return tip,xor(fval(x) for x in children)
    return node(s,children),0
def detached(s,children):
    if not children:return 0
    if s==3:return xor(fval(x) for x in children)
    # This leg was cut at a non-root vertex in an arm; the remaining detached graph
    # has at most two branches and is small. Evaluate the original marking game directly.
    ed=[];ss=[]
    def visit(a,p):
        i=len(ss);ss.append(a[0])
        if i:ed.append((p,i))
        for b in a[1]:visit(b,i)
    visit(node(s,children),-1)
    @memo
    def score(rem,st):
        deg=[0]*len(ss)
        for k,(i,j) in enumerate(ed):
            if rem>>k&1:deg[i]+=1;deg[j]+=1
        moves=[]
        for k,(i,j) in enumerate(ed):
            if not rem>>k&1:continue
            for z in [1,2]:
                d=3-z
                if (deg[i]==1 and not st[i]&d) or (deg[j]==1 and not st[j]&z):continue
                t=list(st);t[i]|=z;t[j]|=d
                moves.append(score(rem^(1<<k),tuple(t)))
        return mex(moves)
    return score((1<<len(ed))-1,tuple(ss))
@memo
def moves(a):
    s,cc=a; out=set()
    # z=1/2 is the status gained at hub by marking its proximal edge 
    for z in [1,2]:
        if cc or s&z:
           out.add((z,None,detached(s|(3-z),cc)))
    for i,c in enumerate(cc):
        rem=cc[:i]+cc[i+1:]
        for z,v,k in moves(c):
            if z:
                # The cut marks one of a's child edges. a has its parent left: saturation impossible.
                a1,k1=construct(s|z,rem)
            else: a1,k1=construct(s,rem+(v,))
            out.add((0,a1,k^k1))
    return frozenset(out)
@memo
def fval(a):
    return mex((fval(v) if not z else 0)^k for z,v,k in moves(a))
states={};order=[]
def index(a):
    if a not in states:
        for v in sorted(x for z,x,k in moves(a) if not z):
            index(v)
        states[a]=len(order)+1;order.append(a)
    return states[a]
for a in arms:index(a)
for a in order:index(dual(a))
print('rooted states',len(order),'initial free sg', [fval(a) for a in arms])
def table():
    with (wdir/'tbl.txt').open('w') as f:
        print(len(order),file=f);print(*(index(a) for a in arms),file=f)
        for a in order:
            opts=sorted((z,index(v) if not z else 0,k) for z,v,k in moves(a))
            print(index(a),index(dual(a)),fval(a),nedge(a),len(opts),*(y for row in opts for y in row),file=f)
def census():
    tokens=['1','2','3','1[12]','1[13]','1[23]','2[12]','2[13]','2[23]']
    cutm=list(map(int,(wdir/'cuts.txt').read_text().split()))
    assert len(set(cutm))==16
    hs=collections.Counter()
    rows=[]
    for mask in range(512):
        if mask&7==7:continue
        ss=tuple(i for i in range(9) if mask>>(i)&1)
        if any(c&mask==c for c in cutm):cat='prot'
        elif len(ss)<=2:cat='degenerate'
        elif sum(i>=3 for i in ss)<=3:cat='small'
        else:cat='solve'
        mass=sum(nedge(arms[i]) for i in ss);hs[cat]+=1;rows.append((cat,mass,mask))
    print(hs)
    with (wdir/'cases.txt').open('w') as f:
        for cat,m,mask in sorted(rows,key=lambda a:a[1]):
            print(mask,m,cat,file=f)
if __name__=='__main__':table();census()
