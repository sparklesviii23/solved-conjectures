"""Rigorous-form lower bounds evaluated numerically; explicit alignments give upper bounds."""
import numpy as np,json,itertools
from pathlib import Path
from scipy.optimize import minimize_scalar
z=np.load('scan.npz');omega=np.exp(2j*np.pi/3);tri=list(itertools.combinations(range(7),3))
hes=np.array([np.roll([0,1,-omega**j],k) for k in range(3) for j in range(3)])/np.sqrt(2)
def align(r,f):
    phases=np.ones(len(f),complex)
    for _ in range(6):
        u,_,v=np.linalg.svd(f.conj().T@(r*phases[:,None]));b=f@(u@v)
        a=(r.conj()*b).sum(1);phases=a/np.maximum(abs(a),1e-12)
    return float(np.sqrt(max(0,1-min(abs(a))**2)))
parts=[(a,b) for a in tri for b in tri if a<b and not set(a)&set(b)]
A,B=np.array(parts).transpose(1,0,2);ii,jj=np.triu_indices(7,1)
out=[]
for k,i,v,f in map(json.loads,open('classified.jsonl')):
    if v is None:continue
    r=z['r'][k,i];p=abs(r@r.conj().T)**2
    cross=p[A[:,:,None],B[:,None,:]];within=np.concatenate((p[A[:,[0,0,1]],A[:,[1,2,2]]],p[B[:,[0,0,1]],B[:,[1,2,2]]]),1)
    per=np.maximum(np.ptp(cross,(1,2)),np.ptp(within,1))/4
    idx=per.argmin();rr=r[np.r_[A[idx],B[idx]]]
    def match(x):
        a,b=np.sqrt(x),np.sqrt(1-x)
        t=np.array([[a,b*omega**j,0] for j in range(3)]+[[a,0,b*omega**j] for j in range(3)])
        return align(rr,t)
    tr=minimize_scalar(match,bounds=(.2,.5),method='bounded').fun
    arr=p.copy();np.fill_diagonal(arr,2)
    out.append(dict(stage=k,row=i,anch=v,full=f,hesse=[max(abs(p[ii,jj]-.25))/2,align(r,hes[:7])],trine=[min(per),tr],flag=[np.sort(arr,axis=1)[:,1].min()/2,1.]))
Path('distances.json').write_text(json.dumps(out))
