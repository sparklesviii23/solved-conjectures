from polish import *
def make(j):
    rng=np.random.default_rng(3532+j);w=None
    while w is None or min(w[:5])<.005:
        t=rng.integers(-70,71,5);b=rng.integers(10,36,5)
        phase=(b+1j*t)**2/(b*b+t*t)
        M=np.array([np.ones(5),phase.real,phase.imag,(phase**2).real,(phase**2).imag])
        if np.linalg.cond(M)>100:continue
        w=np.r_[np.linalg.solve(M,[1,0,0,0,0]),0,0]
    r=np.zeros((7,3),complex);r[:,0]=1;r[:5,1]=phase.real;r[:5,2]=phase.imag;r[5:,1:]=np.eye(2)/2
    return unit(r),w,b,t
def task(args):
    j,r,w,y=args
    val,rec=polish(r,w,y,True);return dict(name=j,v=val,y=rec)
if __name__=='__main__':
    data=list(map(json.loads,open('rules.jsonl')));hard=sorted(data[:220],key=lambda t:t['C'])[:4]
    c=saved();tasks=[(z['name'],unit(c[z['name']]['r']),np.array(z['w']),z['y']) for z in hard]
    for j in range(32):
        r,w,_,_=make(j);tasks.append((str(j),r,w,np.c_[np.ones(7)/7,np.zeros((7,3))]))
    with ProcessPoolExecutor(5) as pool,open('envelope.jsonl','w') as f:
        for x in pool.map(task,tasks):print(json.dumps(x),file=f,flush=True)
