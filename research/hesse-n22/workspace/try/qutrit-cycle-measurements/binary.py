from build import *
import demo
def alt():
    demo.double=lambda p:np.sqrt((1-p[:,0])*(1-p[:,1]))
    C,items=inputs()
    for j,k in enumerate(items):
        if type(k)==list and k[0]=='R':C[j,7:]*=np.sqrt(.75)/.93969262078
    return C,items
def process():
    C,items=alt()
    s=roots(knots())
    pts=vertices([a*b for a,b in zip(s,s[1:])])
    print("centroid",fit(C,items,[.5]*3,[.5]*3)[0],flush=True)
    res=[];L=[]
    for j,x in enumerate(pts):
        f=extreme(x,s)
        v,ans=fit(C,items,x,f)
        res.append(ans)
        L.append((round(v,9),j,[round(float(z),6) for z in x]))
        if j%500==0:print(j,min(L),flush=True)
    print(len([k for k in L if k[0]<.79313]),sorted(L)[:6])
    with gzip.open('binary.gz','wt') as file:json.dump(dict(seq=[str(t) for t in knots()],cases=res),file,separators=(',',':'))
if __name__=="__main__":process()
