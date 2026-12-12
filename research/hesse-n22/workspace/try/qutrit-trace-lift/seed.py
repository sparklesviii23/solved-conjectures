from lift import *
def directions(z,m,h):
    u=z[::4]
    if min(u)<0 or min(u)*h<m*max(u)-1e-8:return []
    a=m/min(u);b=h/max(u)
    return [np.r_[z,np.kron(u,z)*t,1/t] for t in (a,b,np.sqrt(a*b))]
def go(m,N,GG,loops,D=2,extra=2):
    t0=clock()
    g=Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[m*np.geomspace(1,10,N+1),1]),lo=m)
    master.charge=amend
    pool=[];cuts=[]
    initial=collect(0,g.al,D,extra,42)
    sel=np.sort(np.random.default_rng(42).choice(len(initial),GG,replace=False))
    for i in sel:
        r,se,_,base=initial[i]
        so,B,n=build(r,m,g.al,os.getenv('STYLE','full'))
        u=so.solve()
        if 'Solved' not in str(u.status):continue
        F=form(r,B,D,extra)
        pool.append((so,F,n))
        cuts.append(F@u.x[:49])
        cuts.extend(F@w for w in directions(np.array(base),m,m*10))
    a=Program(g,1,D,len(F)-9*(D+1)-2*(D+2),count='NO' not in os.environ)
    a.addtrips(cuts,[('init',i) for i in range(len(cuts))])
    print('lift',m,N,len(pool),g.n,g.w,a.d,clock()-t0,flush=True)
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,F,n) in enumerate(pool):
            so.update(q=np.r_[-z@F,np.zeros(n-49)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-6:
                cuts.append(F@r.x[:49]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
if __name__=='__main__':go(float(sys.argv[1]),*map(int,sys.argv[2:]))
