"""Seeded minimization of the three numerical support objectives."""
from search import np,out,evaluate,sample,outer,json,sys
def main(d):
    w=np.sqrt(2/3) if d==3 else .67058554076
    rng=np.random.default_rng(911*d)
    rows=[];frames=[];costs=[]
    for n in ([5,8] if d==3 else [6,9]):
        frames=[];costs=[]
        f,A=sample(d,n,311+n,False)
        original=f.copy(),A.copy()
        for target in ('A','B','C_lower'):
            f,A=original
            best=float('inf')
            for it in range(14):
                if it:
                    u=.035 if it<7 else .015
                    f1=np.linalg.qr(f+u*(rng.normal(size=f.shape)+1j*rng.normal(size=f.shape)))[0]
                    r=f1/np.linalg.norm(f1,axis=1)[:,None]
                    Q=np.eye(d)-outer(r)
                    z=rng.normal(size=f.shape)+1j*rng.normal(size=f.shape)
                    z=np.einsum('nij,nj->ni',Q,z);z/=np.linalg.norm(z,axis=1)[:,None]
                    A1=(Q@A@Q+.12*outer(z))*np.exp(.09*rng.normal(size=n))[:,None,None]
                    A1/=np.mean(np.trace(A1,axis1=1,axis2=2).real)
                else:f1,A1=f,A
                frames.append(f1.copy());costs.append(A1.copy())
                row=evaluate(f1,A1,w)
                if row[target]<best:
                    best=row[target];f,A=f1,A1
                    np.savez(out/f'walk-{d}-{n}-{target}.npz',f=f,A=A)
                row.update(n=n,step=it,objective=target);rows.append(row)
            (out/f'walk{d}.json').write_text(json.dumps(rows,indent=2))
            np.savez_compressed(out/f'walk-input-{d}-{n}.npz',frames=frames,costs=costs)
            print(d,n,target,best,flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
