"""Exact arithmetic replay for 04_two2. No third-party modules; Python 3.10+.
Checks all core positions and edges and both erasure words explicitly.
The remaining assignment is delegated to the separate 04_positiveprefix lemma.
"""
from collections import Counter,defaultdict
from random import Random
from itertools import product
R=Random(20261214)
stats=Counter()

def skeleton(adj,p,q):
    n=len(adj)
    prev={p:None};order=[p]
    for v in order:
        for w in adj[v]:
            if w not in prev:
                prev[w]=v;order.append(w)
    path=[q]
    while path[-1]!=p:path.append(prev[path[-1]])
    path.reverse()
    d=24*(len(path)%2)
    r=path[1] if d else None
    side={p:0}
    for v in order[1:]:
        side[v]=side[prev[v]]^(v!=r)
    assert side[q]==1
    offs={p:0,q:0}
    if d:offs[r]=24
    occ=[{0},{0}]
    if d:occ[0].add(24)
    scores=set()
    for v in offs:
        for w in adj[v]:
            if w in offs and v<w and side[v]!=side[w]:
                scores.add(offs[v]+offs[w])
    for v in path+order:
        if v in offs:continue
        earlier=[w for w in adj[v] if w in offs]
        assert 1<=len(earlier)<=2 and all(side[v]!=side[w] for w in earlier)
        c=side[v]
        for j in range(1,3*n+1):
            u=(1-2*c)*64*j
            if u in occ[c]:continue
            new={u+offs[w] for w in earlier}
            if scores.isdisjoint(new):
                assert len(new)==len(earlier)
                scores.update(new);occ[c].add(u);offs[v]=u
                break
        else:raise AssertionError
    target={offs[v] for v in offs if v!=q}
    if d:
        assert -d not in scores and -d not in target
        scores.add(-d)
    assert len(target)==len(scores)==n-1
    marks=[(side[v],offs[v])for v in range(n)]
    edges=[(v,w)for v in range(n)for w in adj[v] if v<w]
    # Find the two donor offsets and two promoted offsets per defect.
    out=[]
    for c,o in zip(sorted(scores-target),sorted(target-scores)):
        assert c and abs(c)<=192*n and abs(o)<=192*n
        for y in range(400*n+4,424*n+1,4):
            if c>0:new=[(0,c,-y-c),(1,-y,y+o)]
            else:new=[(1,c,y-c),(0,y,o-y)]
            pos={(i,u)for i,u,t in new}|{(1-i,t)for i,u,t in new}
            assert len(pos)==4
            if all(u not in occ[i]for i,u in pos):
                for i,u in pos:occ[i].add(u)
                out.extend(new)
                break
        else:raise AssertionError
    stats['defect pairs']+=len(out)//2
    stats['bends']+=bool(d)
    return marks,edges,d,out

pm=[4,11,18,25,1,2,6,0,3,7,5,10,8,21,9,13,23,24,12,15,14,17,16,19,26,20,34,22,36,37,27,28,29,30,31,32,33,45,35,47,38,39,40,41,42,43,44,54,46,49,48,51,50,53,52,55]
def rolling(T):
 h=len(pm)
 assert sorted(pm)==list(range(h))
 assert sorted(2*i-t for i,t in enumerate(pm))==[-19,-14,-9,-4]+list(range(5,h+1))
 assert T%h==0 and T>=3*h
 out=[]
 for i,t in enumerate(pm):
    out.extend([(t,2*i),(t+1,2*i+1)])
 for t in range(T):
    if t%h:
      if t>h:out.extend([(t,2*t),(t,2*t+1)])
    else:
      if t>h:out.append((t,2*(t-h)+1))
      if t<T-h:out.append((t,2*(t+h)))
      else:out.append((t,2*t+1))
 assert Counter(a for a,b in out)==Counter({i:2 for i in range(T)})
 assert sorted(f for t,f in out)==list(range(2*T))
 D=Counter(f-t for t,f in out)
 assert D==Counter({i:2 for i in [-19,-14,-9,-4]+list(range(5,T+1))})+Counter({1:1})-Counter({T-2*h+1:1})
 # Alternating color classes: two singleton D endpoints; make D=1 high.
 at=defaultdict(list);ad=defaultdict(list)
 for j,(t,f) in enumerate(out):at[t].append(j);ad[f-t].append(j)
 side=[None]*(2*T)
 for j in [ad[1][0]]+list(range(2*T)):
    if side[j]!=None:continue
    side[j]=1
    todo=[j]
    for x in todo:
       t,f=out[x]
       for y in at[t]+ad[f-t]:
          if y==x:continue
          if side[y] is None:
             side[y]=1-side[x];todo.append(y)
          else:assert side[x]!=side[y]
 assert all(side[j]==1 for j in ad[1])
 return [(t,f,side[j])for j,(t,f) in enumerate(out)]

def board(sk,p,q,nheads,weights,widths,test,spread):
    named,initial,d,corr=sk
    n=len(named)
    assert nheads[0]>=nheads[1]>=4096*(n+12)
    origins=[p,q];tags=named.copy();edges=initial.copy();w=weights.copy()
    spent=[0,0];marked=set(range(n))
    def item(c,h,a,mark=True):
        j=len(tags)
        tags.append((c,h));w.append(a)
        if mark:marked.add(j)
        return j
    def head(source,c,h,debit=0,unmarked=False):
        j=item(c,h,widths[source]-debit,not unmarked)
        spent[source]+=1;edges.append((origins[source],j))
        return j
    def promotion(c,h,parent):
        j=head(c,1-c,parent,1)
        k=item(c,h,0)
        edges.append((j,k))
    for t in range(1,d):head(0,0,-t,0,True)
    for row in corr:promotion(*row)
    sub=Counter(c for c,h in tags)
    aa,bb=[sub[c]+nheads[1-c]-spent[1-c]for c in (0,1)]
    delta=bb-aa
    assert delta>=-n-44
    H=max(168,(delta+3)//2)
    H+=(-H-d)%56
    r,s=test
    g=2*H-delta+r-s
    J=g+r
    M=640*n+8*J
    assert g>=1 and J<=n+492
    for j in range(1,J+1):
        c=1 if j<=g else 0
        t=int(spread==c and (j==1 or j==J and c==0))
        v=M+8*(J+j)
        u=M+8*j
        p1=u+v;p2=2*M+8*(3*J+j)
        v+=t
        sign=1-2*c
        promotion(c,sign*(p1-v),-sign*p1)
        promotion(c,sign*(p1+p2-v),-sign*p2)
        promotion(1-c,-sign*v,sign*(p1+p2))
    assert len(set(tags))==len(tags)
    bound=2648*n+43296
    assert max(abs(h)for c,h in tags)<=bound
    for c in (0,1):
        pos=sorted(h for j,(k,h)in enumerate(tags)if c==k and j in marked)
        assert all(y-x>=4 for x,y in zip(pos,pos[1:]))
    sub=Counter(c for c,h in tags)
    a,b=[sub[c]+nheads[1-c]-spent[1-c]for c in (0,1)]
    A=[None]*a;B=[None]*b
    ranks=[]
    for j,(c,h) in enumerate(tags):
        v=(d,b-1)[c]+h
        bank=(A,B)[c]
        assert 0<=v<len(bank) and bank[v] is None
        bank[v]=j;ranks.append(v)
    for c,bank in enumerate((A,B)):
        for v,x in enumerate(bank):
            if x is not None:continue
            j=head(1-c,c,v-(d,b-1)[c],0,True)
            ranks.append(v);bank[v]=j
    assert spent==list(nheads)
    assert b-a==2*H-s
    T=H+d;K=a+b
    assert T%56==0 and T>=168
    assert 0<=2*H+d+24<b-bound-3
    low=B[:H][::-1]+A;high=B[H:]
    assert len(low)-len(high)==K%2
    assert low[T]==p and high[-1]==q and low[-1]not in marked
    assert not (set(B[:2*H+d+24])&marked)
    assert {j for j in low[:T+23]if j in marked}=={p}
    Y=low[-1]
    F=sum(w)
    assert F-1>K+48>=2*T and w[Y]>=2
    label=[0]*K
    for j,v in enumerate(low):label[v]=-j
    for j,v in enumerate(high):label[v]=F+1+j
    good=bytearray(K-1)
    for x,y in edges:
        length=abs(label[x]-label[y])
        j=length-1-(F if length>T else 0)
        assert 0<=j<K-1 and not good[j]
        good[j]=1
    assert len(edges)==sum(good)==K-1
    stats['boards']+=1;stats['core edges']+=len(edges)
    counts=w.copy();seen=bytearray(2*T);owners=set()
    for t,f,c in rolling(T):
        J=(low,high)[c]
        u=T+t-f;v=J[u]
        assert v not in marked and not seen[f] and v not in owners
        owners.add(v)
        seen[f]=1;counts[v]-=1
        x=(F-t,1+t)[c]
        assert abs(x-label[v])==F+T-f
    assert sum(seen)==2*T and counts[Y]==w[Y]
    stats['erased']+=2*T
    # Use the interleaving ending at low. For even K, high then low;
    # for odd K, low then high.
    seq=[0]*K
    seq[(K+1)%2::2]=low
    seq[K%2::2]=high
    orig=sum(r*z for r,z in zip(ranks,w))+sum(w[v]for v in B)
    V=sum(w[v]for v in high)
    residue=(orig+F*(a-1))%2
    flags=[]
    for trim in range(2):
        counts[Y]-=trim
        C=F-trim-2*T+1
        word=[counts[v] for v in seq]
        word[0]+=1
        assert min(word)>=0 and sum(word)==C
        assert min(word[:2*(T-4)])>=1
        assert min(word[2*(T-4):2*(T-1)])>=2
        assert word[-1]>=1 and word[-3]>=2 and word[-4]>=1
        lag=[-10,-10];s=0
        for i,z in enumerate(word):
            if i>=2*(T-1) and z<2:
                assert i-lag[i%2]>=8
                lag[i%2]=i
            s+=z*((i+1)//2+(C+1)*(i%2))
        assert s%2==(orig-trim*(a-1)+(F-trim)*(V+T-H))%2
        flags.append(s%2)
    if all(flags):assert residue==1
    if widths==(2,2):
        faults=[(weights[j]+1+len([e for e in initial if j in e]))%2 for j in range(n)]
        faults[p]^=nheads[0]%2;faults[q]^=nheads[1]%2
        t=sum(faults)%2
        assert (K+F)%2==t
        assert residue==(sum(f*(ranks[i]+tags[i][0])for i,f in enumerate(faults))+t*(a-1))%2
    return residue

def trial(adj,p,q,xtra):
    n=len(adj)
    weights=[R.randrange(7)for _ in range(n)]
    sk=skeleton(adj,p,q)
    nheads=[4096*(n+12)+xtra,4096*(n+12)]
    for widths in ((2,2),(3,2),(2,3),(3,3)):
        val={rs:board(sk,p,q,nheads,weights,widths,rs,None)
             for rs in product(range(2),range(2))}
        if widths==(2,2):
            assert min(val.values())==0
        for c in (0,1):
            v=board(sk,p,q,nheads,weights,widths,(1,0),c)
            assert val[1,0]^v==widths[c]%2
        stats['groups']+=1

def go():
    for n in [2,3,4,8,13,18]:
        for choice in range(2):
            adj=[[]for _ in range(n)]
            for i in range(1,n):
                z=i-1 if choice==1 else R.randrange(i)
                adj[i].append(z);adj[z].append(i)
            p,q=(0,n-1)if choice==1 else R.sample(range(n),2)
            trial(adj,p,q,(choice==0)*R.randrange(3200*n))
    print(dict(stats))

if __name__=='__main__':go()
