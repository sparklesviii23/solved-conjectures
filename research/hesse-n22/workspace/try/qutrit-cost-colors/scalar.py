from normal import *
from anchor import make
import kernel,normal
def shape(R,D=2):
    # pure scalar part from ordered (i,j,k), with marker delta = m/sum s_i
    P=R[:,:,None]*R[:,None,:].conj()
    total=np.zeros(2*(D+1)+D+2)
    for i,j,k in permutations(range(3)):
        X,Y,Z=P[i],P[j],P[k];L=Z-I/3
        x=np.trace(X@Y).real;r=2*x-1
        e=np.trace(X@L).real;h=np.trace(X@Y@L).real
        total+=np.r_[[v*r**l for l in range(D+1) for v in (e,h)],r**np.arange(D+2)]
    return total
def run(lo,N,loops,D=2,nr=0):
    t0=clock();extra=2;m=2*(D+1)+D+2
    g=Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[lo*np.geomspace(1,10,N+1),1]),lo=lo)
    def aug(p,q,s,t,x,y,D,_):
        v=charge(p,q,s,t,x,y,D,extra)
        u=(p+q)/3;r=2*x-1
        w=np.stack([z*r**l for l in range(D+1) for z in (u-p-q*x,-2*u*x)]+[(1-p-q)*r**l for l in range(D+2)],axis=-1)
        return np.concatenate([v,lo*w],axis=-1)
    normal.charge=aug
    a=Program(g,1,D,extra+m)
    rng=np.random.default_rng(42);pool=[];cuts=[]
    for r in grid(rng,nr):
        so,b=make(r);q=so.solve()
        if 'Solved' not in str(q.status):continue
        f=features(r,b,D,extra).sum(0)
        V=np.zeros((len(f)+m,23))
        V[:len(f),:12]=f;V[len(f):,-1]=shape(r,D)
        pool.append((so,V));cuts.append(V@q.x)
    print('scalar',D,lo,N,len(pool),len(g.s),len(g.i),flush=True)
    a.addtrips(cuts,[('init',i) for i in range(len(pool))])
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if Z[-1]<1e-7:
            print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,V) in enumerate(pool):
            so.update(q=-z@V)
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(V@r.x);tags.append(('trip',i,it))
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
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:]))
