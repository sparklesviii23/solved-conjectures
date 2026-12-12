from master import *
from polygon import polygon
from cone import make
def trial(v,lo,N,cycles=8,D=2,extra=2,rays=-1):
    t0=clock();R=1/((1-v)/3)-2
    g=polygon(Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[lo*np.geomspace(1,R,N+1),1]),lo=lo,v=v))
    a=Program(g,1,D,extra,count='NOCNT' not in os.environ)
    pool=[];rng=np.random.default_rng(42)
    for r in grid(rng,0):
        so,b=make(r,alpha=g.al)
        w=so.solve()
        if 'Solved' not in str(w.status):continue
        f=features(r,b,D,extra).sum(0)
        pool.append((so,f,w.x[:12]))
    a.addtrips([f@t for _,f,t in pool],[('init',i) for i in range(len(pool))])
    print('one type',v,lo,N,len(pool),g.n,len(g.i),flush=True)
    for it in range(cycles):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,F,_) in enumerate(pool):
            so.update(q=np.r_[-z@F,np.zeros(10)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(F@r.x[:12]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
if __name__=='__main__':trial(float(sys.argv[1]),float(sys.argv[2]),*map(int,sys.argv[3:]))
