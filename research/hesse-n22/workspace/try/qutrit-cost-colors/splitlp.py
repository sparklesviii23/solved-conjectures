from smooth import *
from cone import make
import itertools
def split(pivots,lo,N,GG,loops,D=2,extra=2):
    K=len(pivots)+1;ranges=list(zip([lo]+pivots,pivots+[lo*10]))
    def tag(p,s):
        return np.searchsorted(pivots,s)
    s=np.unique(np.r_[lo*np.geomspace(1,10,N+1),1])
    pp=np.linspace(1/(3*N),1/3,N)
    g=Grid(19,pp,s,lo,tag=tag)
    a=Program(g,K,D,extra)
    rng=np.random.default_rng(42);t0=clock()
    pool=[];cuts=[];tags=[]
    initial=collect(0,g.al,D,extra,42)
    sel=np.sort(rng.choice(len(initial),GG,replace=False))
    for h in sel:
        r,_,f,_=initial[h]
        for c in itertools.product(range(K),repeat=3):
            limits=[ranges[i] for i in c]
            so,b=make(r,alpha=g.al,bounds=limits)
            q=so.solve()
            if 'Solved' not in str(q.status):continue
            k=[c[i]*K+c[(i+j)%3] for i in range(3) for j in (1,2)]
            u=np.unique(k)
            J=(u[:,None]*a.d+np.arange(a.d)).ravel()
            V=np.vstack([f[np.array(k)==ind].sum(0) for ind in u])
            pool.append((h,c,so,J,V))
            cut=np.zeros(a.m);cut[J]=V@q.x[:12]
            cuts.append(cut);tags.append(('init',h,c))
    print('types',ranges,'grid',N,'pairs',g.w,'trips',len(pool),'free',a.m,'time',clock()-t0,flush=True)
    a.addtrips(cuts,tags)
    rng.shuffle(pool)
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if Z[-1]<1e-7:
            print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for h,c,so,J,V in pool:
            so.update(q=np.r_[-z[J]@V,np.zeros(10)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-6:
                cut=np.zeros(a.m);cut[J]=V@r.x[:12]
                cuts.append(cut);tags.append(('trip',h,c,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
    if os.getenv('SAVE'):
        np.savez(os.getenv('SAVE'),Z=Z)
        for tag,w in a.support()[:18]:
            if tag[0]=='pair':
                _,h,b,k=tag;i,j=g.i[b],g.j[b]
                print('e',round(float(w),6), np.round([g.p[i],g.p[j],g.s[i],g.s[j],g.x[b,k],g.y[h,b,k],g.z[h,b,k]],5))
            elif tag[0]=='node':
                i=tag[1];print('node',round(float(w),6),g.p[i],g.s[i])
            else:print(tag,round(float(w),6))
if __name__=='__main__':split([float(v) for v in sys.argv[1].split(',')],float(sys.argv[2]),*map(int,sys.argv[3:]))
