"""Re-solve hard GPU cases with the unrestricted lock and independent admissibility."""
from seeds import *
from evaluate import calc
from lock import Lock,perp_basis
from itertools import combinations
def check(row):
    c=row['geometry'];r=unpack(c['r']);k,w=kappa_star(r);lk=Lock(7);level,x=lk.best(r,.7,1,18)
    A=np.einsum('i,ij,ik->jk',np.array(c['weights']),r,r.conj())
    ev=np.linalg.eigvalsh(A); assert ev[-1]<=(2+1e-7)*ev[0]
    assert x is not None
    y=np.array(row['cost']);mine=np.min(y[:,0]-np.linalg.norm(y[:,1:],axis=-1))
    assert mine>=-1e-10 and abs(2*y[:,0].sum()-1)<1e-9
    y2=np.array(row['weighted_cost'])
    assert min(y2[:,0]-np.linalg.norm(y2[:,1:],axis=-1))>=-1e-10 and abs(2*y2[:,0].sum()-1)<1e-9
    triples=list(combinations(range(7),3));act=sorted([(float(x[17*i]),T) for i,T in enumerate(triples) if x[17*i]>1e-6],reverse=True)
    return dict(name=c['name'],unrestricted=level,kstar=k,weight_spectrum=ev.tolist(),pay=row['pay'],weighted_margin=row['weighted_margin'],
                trace_range=[2*y[:,0].min(),2*y[:,0].max()],anisotropy=(np.linalg.norm(y[:,1:],axis=-1)/np.maximum(y[:,0],1e-15)).tolist(),
                triple_masses=act)
if __name__=='__main__':
    from multiprocessing import Pool
    d=json.loads((ROOT/'gpu-result.json').read_text())
    with Pool(4) as p:out=list(p.imap_unordered(check,d['hard']))
    (ROOT/'polished.json').write_text(json.dumps(sorted(out,key=lambda a:a['unrestricted']),indent=2))
