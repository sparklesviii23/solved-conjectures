# Colon bound (proved in result.md): for W subset [n], (I : prod_{w in W} t_w) = J(G-W) T, hence
# sdepth(T/I) <= sdepth(T/J(G-W)T) <= 2|W| + gamma(G-W)   (Theorem 1.10(a) of the source in 2n variables).
# Prints graphs with B(G) := min_W [2|W| + gamma(G-W)] < gamma(G): each is a counterexample to Conj 2.7.
import sys, random; sys.path.insert(0,__file__.rsplit('/',1)[0])
from math import comb
from poset import indsets, parse
def gam(n,g):  # gamma with the convention of the source; n>=1
    return max(d for d in range(0,2*n) if comb(3*n-d-1,n)>=g)
def ind_count(n,adj,W):
    V=[v for v in range(n) if not W>>v&1]; c=0
    for S in range(1<<n):
        if S&W: continue
        if all(not(S>>v&1) or not(adj[v]&S) for v in V): c+=1
    return c
def bound(n,E):
    adj=[0]*n
    for u,v in E: adj[u]|=1<<v; adj[v]|=1<<u
    g=ind_count(n,adj,0); G0=gam(n,g); best=(G0,0)
    for W in range(1,(1<<n)-1):
        k=bin(W).count('1'); b=2*k+gam(n-k,ind_count(n,adj,W))
        if b<best[0]: best=(b,W)
    return g,G0,best
if __name__!='__main__': pass
elif sys.argv[1]=='file':
    tot=bad=0
    for line in open(sys.argv[2]):
        n,E=parse(line); g,G0,(b,W)=bound(n,E); tot+=1
        if b<G0: bad+=1; print(n,[(u+1,v+1) for u,v in E],'g',g,'gamma',G0,'bound',b,'W',[i+1 for i in range(n) if W>>i&1])
    print('graphs',tot,'with bound<gamma',bad)
elif sys.argv[1]=='stars':
    for n in range(3,int(sys.argv[2])+1):
        g=2**(n-1)+1; G0=gam(n,g); b=2+gam(n-1,2**(n-1))
        print('K_{1,%d}'%(n-1),'n',n,'g',g,'gamma',G0,'2+gamma(empty n-1)',b,'COUNTEREXAMPLE' if b<G0 else '')
else:
    n=int(sys.argv[2]); T=int(sys.argv[3]); random.seed(7); bad=0
    for t in range(T):
        p=random.random(); E=[(u,v) for u in range(n) for v in range(u+1,n) if random.random()<p]
        g,G0,(b,W)=bound(n,E); bad+=b<G0
    print('n',n,'random graphs',T,'with bound<gamma',bad)
