"""Exact integer Bernstein replay. No LP solver or numerical package required."""
from pathlib import Path
import sys,json
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nets import net,nodes,degree,F,split
assert __debug__
C=2**62
L=128
def pack(h):
    return int.from_bytes(b''.join((x+C).to_bytes(L//8,'little')for x in h),'little')
def mask(j,r):return sum(1<<(L*i)for i,p in enumerate(nodes)if p[j]==r)
U=sum(1<<(L*i)for i in range(len(nodes)))
low=U*((1<<63)-1);top=U<<127
M=[[mask(j,r)*((1<<63)-1)for r in range(n+1)] for j,n in enumerate(degree)]
def halves(x,j):
    n=degree[j]
    h=L*prod(v+1 for v in degree[j+1:])
    a=b=0
    for i in range(n+1):
        a|=(x&M[j][0])<<(i*h)
        b|=x&M[j][n-i]
        if i<n:x=((x+(x>>h))>>1)&low
    return a,b
def needed(tree):
    if type(tree)==int:return {tree}
    assert isinstance(tree,list)and tree
    if type(tree[0])==int:
        assert len(tree)==3 and tree[0] in range(4)
        return needed(tree[1])|needed(tree[2])
    return {i for i,k in tree}
def check(name):
    target,tree=json.loads(Path(name).read_text())
    t=F(target)
    assert t>=F('.00357936792488')
    Y=net(t)
    assert max(max(map(abs,v)) for v in Y)<C
    G={i:pack(v)for i,v in enumerate(Y)}
    # Cross-check the first subdivision in every coordinate with list arithmetic.
    for i,g in G.items():
        for j in range(4):
            assert halves(g,j)==tuple(map(pack,split(Y[i],j)))
    count=[0]*4
    depth=0
    def verify(g,c,d):
        nonlocal depth
        depth=max(d,depth)
        if type(c)==int:
            count[int(c!=0)]+=1
            c=[[c,1]]
        elif type(c[0])==int:
            j,x,y=c
            a,b=needed(x),needed(y)
            pieces={i:halves(g[i],j)for i in a|b}
            verify({i:pieces[i][0]for i in a},x,d+1)
            verify({i:pieces[i][1]for i in b},y,d+1)
            return
        else:count[2]+=1
        assert all(type(i)==int and type(k)==int and k>0 for i,k in c)
        w=sum(k for i,k in c)
        assert 0<w<2**60
        # The lower net is for the target minus a nonnegative sum of
        # necessary tests. With no target coefficient require strict positivity.
        lo=C*w+(0 if any(i==0 for i,k in c) else 1)
        z=sum(k*g[i]for i,k in c)
        assert (z+(2**127-lo)*U)&top==top
        count[3]+=len(c)
    verify(G,tree,0)
    print("target",t,"depth",depth,"leaves",sum(count[:3]))
    print("direct",count[0],"discarded",count[1],"mixed",count[2],"coefficients",count[3])
    print("PASS")
if __name__=="__main__":check(sys.argv[1])
