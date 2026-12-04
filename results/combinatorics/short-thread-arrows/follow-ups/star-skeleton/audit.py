"""Independent edge-by-edge local-table audit, inventory checks, and optional full-tree reference crosscheck."""
from pathlib import Path
from functools import cache
from itertools import chain
import subprocess,sys
D=Path(__file__).parent
import table as t
def raw(a):
    E=[];S=[]
    def visit(branch,p):
        u=len(S);v,cc=branch;S.append(v)
        if p>=0:E.append((p,u))
        for b in cc:visit(b,u)
    visit(a,-1);R=(1<<len(E))-1
    @cache
    def val(ee,ss):
        deg=[0]*len(S)
        for k,(u,v) in enumerate(E):
            if ee&(1<<k):deg[u]+=1;deg[v]+=1
        vals=set()
        for k,(u,v) in enumerate(E):
            if ee&(1<<k):
                for i,j in [(1,2),(2,1)]:
                    if (deg[u]==1 and not(ss[u]&j)) or (deg[v]==1 and not(ss[v]&i)):continue
                    s=list(ss);s[u]|=i;s[v]|=j;vals.add(val(ee^(1<<k),tuple(s)))
        ans=0
        while ans in vals:ans+=1
        return ans
    return E,S,R,val
def rootopts(a):
    # The free hub is kept as vertex 0. Remove one oriented edge,
    # then carve out the attached root-arm, stopping at every free separation.
    E,S,R,sg=raw(t.node(3,[a]));S=tuple(S);opts=set()
    assert sg(R,S)==t.fval(a)
    for k,(u,v) in enumerate(E):
        for i,j in [(1,2),(2,1)]:
            N=R^(1<<k);s=list(S);s[u]|=i;s[v]|=j;s=tuple(s)
            if (not any(k!=l and u in e for l,e in enumerate(E)) and not(S[u]&j)) or (not any(k!=l and v in e for l,e in enumerate(E)) and not(S[v]&i)):continue
            if u==0:opts.add((i,None,sg(N,s)));continue
            used=1
            def traverse(w,p):
                nonlocal used
                cc=[]
                if s[w]!=3:
                    for l,(i,j) in enumerate(E):
                        if (N>>l)&1 and i==w:
                            used|=1<<l;cc.append(traverse(j,w))
                return t.node(s[w],cc)
            nxt=traverse(1,0); opts.add((0,nxt,sg(N&~used,s)))
    return opts
def check_rows():
    cases=[(int(a),int(b),c) for a,b,c in (l.split() for l in (D/'cases.txt').read_text().splitlines())]
    assert len(cases)==448 and len(set(a for a,_,_ in cases))==448
    logs=[l.split() for l in (D/'stars.log').read_text().splitlines()]
    domain={(a,b) for a,b,c in cases if c=='solve'}
    assert len(logs)==len(domain)==31
    assert {(int(r[0]),int(r[1])) for r in logs}==domain
    assert all(r[2]=='solve' and int(r[3])==int(r[1])%2 and int(r[4])==1 for r in logs)
    small=[l.split() for l in (D/'small.log').read_text().splitlines()]
    assert len(small)==97 and {(int(r[0]),int(r[1])) for r in small}=={(a,b) for a,b,c in cases if c=='small'}
    assert all(r[2]=='small' and int(r[3])==int(r[1])%2 and int(r[4])==1 for r in small)
    print('Domain 448 distinct signatures, all 97 lower-hub + 31 hard cases verified; max hard mass',max(b for a,b in domain))
def ref():
    # sibling C++ graph solver (no rooted branch-table input) reconstructs the tree from scratch
    domain=[(int(a),int(b)) for a,b,c in (l.split() for l in (D/'cases.txt').read_text().splitlines()) if c=='solve' and int(b)<=23]
    lines=[]
    for mask,m in domain:
        E,S,R,sg=raw(t.node(0,[t.arms[i] for i in range(9) if mask>>i&1]))
        f=sum((1<<i) for i,x in enumerate(S) if x==3)
        lines.append(' '.join(map(str, [m+1]+list(chain.from_iterable(E))+[f,f])))
    proc=subprocess.run([str((D/'independent-reference').resolve())],input='\n'.join(lines)+'\n',text=True,check=True,stdout=subprocess.PIPE)
    assert list(map(int, proc.stdout.split()))==[m%2 for mask,m in domain]
    print('Independent whole-tree full-mex solver on',len(domain),'hard masks through 23 edges passed')
if __name__=='__main__':
    total=0
    for a in t.order:
        opts=rootopts(a);assert opts==set(t.moves(a)),(a,opts^set(t.moves(a)));total+=len(opts)
    print('Independent graph extraction verified all',len(t.order),'rooted branch types,',total,'distinct tagged transitions, and free Grundy values')
    if '--ref' in sys.argv:ref()
    if '--local' not in sys.argv:check_rows()
