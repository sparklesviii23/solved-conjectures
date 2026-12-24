import sys
exec(open('cz.py').read().split("R=int(sys.argv[1])")[0])
def bymax(r,n):
    cnt=[0]*(n+1)
    def dfs(poly,depth,mx):
        if depth==r: cnt[mx]+=1; return
        ymin=min(v[1] for v in poly)
        top=n if ymin==0 else min(n,int(2/ymin)+1)
        for k in range(1,top+1):
            p=strip(poly,k)
            if p is None: continue
            dfs([(v[1],k*v[1]-v[0]) for v in p],depth+1,max(mx,k))
    dfs(T0,0,0); return cnt
for r in range(1,int(sys.argv[1])+1):
    c=bymax(r,4*r+8)
    print(r,[x-r for x in c[1:]],flush=True)
