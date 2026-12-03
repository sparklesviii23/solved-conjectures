"""Generate numerical proposals only. verify_rational.py checks the actual bounds."""
import argparse,gzip,json,sys
from pathlib import Path
import numpy as np
import verify_rational as v
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'search'))
import partition_sdp as s
n=10**12
def quant(M):
    x=[M[i,i].real for i in range(3)]
    for i,j in ((0,1),(0,2),(1,2)):x.extend([M[i,j].real,M[i,j].imag])
    return [int(round(q*n)) for q in x]
def qtrace(M,total):
    h=quant(M);h[2]=total-h[0]-h[1];return h
def run(input_path=None,output_path=None):
    data=dict(denom=n)
    if input_path:
        data['rays']=json.loads(input_path.read_text())
        P=v.gaussian_frame(data['rays'])
        raw=np.array(data['rays'],dtype=float)
        R=raw[...,0]+1j*raw[...,1]
        R/=np.linalg.norm(R,axis=1)[:,None]
    else:
        seed=[np.array([0,1,complex(x,y)]) for x,y in v.ratios()]
        R=np.array([np.roll(z/np.linalg.norm(z),r) for r in range(3) for z in seed])
        P=v.frame()
    dets=[v.determinant(v.add(v.add(P[i],P[j]),P[k])) for i,j,k in v.TRIPLES]
    for mode,alpha in [('half',.5),('one',1),('two',2),('adaptive',None)]:
        ans=s.PartitionSDP(adaptive=alpha is None,tolerance=1e-10).solve(R,alpha=alpha,details=True)
        out=dict(W=[qtrace(w,0) for w in ans['witness']],H=[quant(x) for x in ans['support']],d=[])
        for k,t in enumerate(s.TRIPLES):
            shifts=ans['support_shifts'][k]
            er=min(np.linalg.eigvalsh(ans['support'][k]+d*np.eye(3)-ans['witness'][i])[0] for i,d in zip(t,shifts))
            out['d'].append([int(np.ceil(n*(x+max(0,-er)+1e-10))) for x in shifts])
        if alpha is None:
            p=np.maximum(ans['probabilities'],0)
            out['p']=(np.rint(n*p/p.sum()).astype(np.int64)).tolist()
        blocks=[]
        shrink=1e-7
        for m,X in zip(ans['masses'],ans['effects']):
            if m<=1e-7:
                A=[np.eye(3)/3]*3
            else:
                A=(X/m); e=np.linalg.eigvalsh(A).min()
                lam=min(1-shrink,(1-shrink)/(1+3*max(0,-e)))
                A=lam*A+(1-lam)*np.eye(3)/3
            blocks.append([qtrace(x,n) for x in A[:2]])
        out['Q']=blocks
        out['h']=int(ans['v']*(1-shrink)*n)
        out['lower']=out['h']*100000//n - int(mode=='adaptive')
        out['upper']=int(ans['v']*1e5)+2
        print(mode,ans['v'],flush=True)
        if input_path:
            # Start near the floating optimum. Keep only outward-certified intervals.
            for width in (3,10,50,250,1000):
                out['upper']=int(ans['v']*1e5)+width
                out['lower']=out['h']*100000//n-width
                for floor in ('1/10','1/20','1/100','1/1000'):
                    out['edge_floor']=floor
                    try:
                        v.check(out,P,dets,mode,n)
                    except AssertionError:
                        continue
                    break
                else:
                    continue
                break
            else:
                raise ValueError('Numerical proposal did not certify; no interval emitted.')
        data[mode]=out
    v.verify(data)
    (output_path or here/'rational.json.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rays',type=Path,help='JSON array of nine rays, each three integer [real,imag] pairs')
    parser.add_argument('--out',type=Path)
    opts=parser.parse_args()
    if opts.rays and not opts.out:
        parser.error('Pass --out for a custom frame.')
    run(opts.rays,opts.out)
