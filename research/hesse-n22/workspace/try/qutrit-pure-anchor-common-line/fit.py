from real import *
@lru_cache(maxsize=1024)
def matControls(x,y):
    U,a=controls(x,y)
    return [{p:np.array([b/a for b in v])for p,v in t.items()} for t in U]
def values(box,P):
    x,y,a,b=box;U=matControls(x,y);V=matControls(a,b)
    M=np.zeros((18,18,19,19))
    for k,W in enumerate(P):
        for (i,j),D in zip(pairs,W):
            for l,r,z in D:
                if z:M[:,:,i,j]+=np.outer(U[k//2][l],V[k%2][r])*(z/den)
    return M
def bad(M):
    try:
        np.linalg.cholesky(M.swapaxes(2,3))
        return False
    except np.linalg.LinAlgError:return True
def decide(box,P):
    x,y,a,b=box;M=values(box,P)
    if not bad(M):return -1
    if y-x>6*(b-a):return 0
    if b-a>6*(y-x):return 1
    rows=np.linalg.eigvalsh(M,UPLO="U")[:,:,0]
    v0=max(0.,-np.min(rows[:,[0,-1]]));v1=max(0.,-np.min(rows[[0,-1],:]))
    if max(v0,v1)<1.e-9:return int(y-x<b-a)
    return int(v1>v0)
def search(sign,name):
    nodes={};t0=time.perf_counter();leaves=[]
    def get(x,y):
        if (x,y)not in nodes:nodes[x,y]=vertex(sign,x,y)
        return nodes[x,y][1]
    def walk(box,depth=0):
        P=[get(x,y) for x,y in corner(box)]
        k=decide(box,P)
        if k<0:
            leaves.append(box)
            if len(leaves)%20==1:print("rectangles",len(leaves),"vertices",len(nodes),"depth",depth,"box",list(map(float,box)),"seconds",time.perf_counter()-t0,flush=True)
            return None
        assert depth<32,box
        return [k,*[walk(q,depth+1)for q in children(box,k)]]
    T=walk(domain)
    used={v for box in leaves for v in corner(box)}
    arr=[[x.numerator,x.denominator,y.numerator,y.denominator,nodes[x,y][0]]for x,y in sorted(used)]
    print("finished",sign,len(leaves),len(arr),time.perf_counter()-t0)
    Path(name).write_text(json.dumps(dict(sign=sign,nodes=arr,tree=T),separators=(',',':'))+'\n')
if __name__=="__main__":search(int(sys.argv[1]),sys.argv[2])
