import os,sys,json
from pathlib import Path
sys.dont_write_bytecode=True
OLD=Path(__file__).resolve().parent.parent/'qutrit-polar-plus-anchored'
sys.path.insert(0,str(OLD))
from run import cases,solve,build,T,SIG,I,np,ProcessPoolExecutor
def saved():
    c=cases(True);names=json.loads((OLD/'ranking.json').read_text())['top100']
    return {k:v for k,v in c.items() if k in names or set(v['groups'])&{'survivor','barrier','finalist'}}
def unit(z):return z/np.linalg.norm(z,axis=1)[:,None]
def fix(z,w):
    z=unit(z);w=np.asarray(w,float);w=w/w.sum()
    e,u=np.linalg.eigh((z.T*w)@z.conj());h=(u*np.sqrt(np.maximum(e,e[-1]/2)/e))@u.conj().T
    a=z@h.T;w=w*(abs(a)**2).sum(1);return unit(a),w/w.sum()
def work(kv):
    idx,(name,r,w)=kv;rng=np.random.default_rng(18000+idx)
    noise=lambda:rng.normal(size=(7,3))+1j*rng.normal(size=(7,3))
    if r is None:
        w=rng.uniform(.1,1,7)
        if idx%3==0:w[:2]=0
        if idx%3==1:
            # Every ray has axial mass 1/2, witnessing kappa* >= 2.
            # Two regular plane trines in orthogonal directions, 7th arbitrary at same latitude.
            z=unit(noise());z[:6]=0
            for j in range(6):
                z[j,0]=1;z[j,1+j//3]=np.exp(1j*(2*np.pi*(j%3)/3+(idx+1)*(j//3)))
            z[6,0]=1;z[6,1:]/=np.linalg.norm(z[6,1:]);r=unit(z);w=np.array([1/6]*6+[0.])
        else:r,w=fix(noise(),w)
    else:r,w=fix(r,w)
    value=lambda z:solve(z,steps=17)['v']
    best=value(r);initial=best;history=[best]
    for step in [.045,.025,.014,.006,.003,.001,.0003,.00008,.00002,.000006]:
        for _ in range(4):
            q,p=fix(r+step*noise(),w*np.exp(step*rng.normal(size=7)))
            val=value(q)
            if val<best:r,w,best=q,p,val
        history.append(best)
    last=solve(r,steps=24)
    return dict(name=name,start=initial,v=last['v'],history=history,w=w.tolist(),r=[r.real.tolist(),r.imag.tolist()])
if __name__=='__main__':
    c=saved();rank=json.loads((OLD/'refined.json').read_text());starts=[a['name'] for a in sorted(rank,key=lambda a:a['v'])[:10]];starts=list(dict.fromkeys(starts+['library-barrier']))
    data=[(n,c[n]['r'],c[n]['w']) for n in starts]+[(f'fresh-{i}',None,None) for i in range(30)]
    with ProcessPoolExecutor(7) as pool,open('adversaries.jsonl','w') as f:
        for a in pool.map(work,enumerate(data)):print(json.dumps(a),file=f,flush=True)
