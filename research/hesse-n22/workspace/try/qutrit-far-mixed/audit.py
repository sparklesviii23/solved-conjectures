from sweepmix import frames,volume
from oracle import instance
import numpy as np
from pathlib import Path
from itertools import combinations
import csv
rows=list(csv.DictReader(open('scores.csv')))
D=np.array([[float(r[key]) for key in ['nu','cmax','pmin','pmax','visibility','price2','gap2','small_share','large_share','psd_error']] for r in rows])
assert len(rows)==6300 and np.isfinite(D).all()
def report(ix,label):
    sel=np.flatnonzero(ix)
    if not len(sel):return
    j=sel[D[sel,4].argmin()]
    print(label,len(sel),j,rows[j]['n'],rows[j]['kind'],'v %.9f nu %.7f cmax %.7f'%(D[j,4],D[j,0],D[j,1]))
for lo,hi in zip([0,.0001,.001,.005,.01,.02,.03,.04,.05,.075,.09,.0925,.095,.10,.125,.15],[.0001,.001,.005,.01,.02,.03,.04,.05,.075,.09,.0925,.095,.10,.125,.15,.167]):
    report((D[:,0]>=lo)&(D[:,0]<hi),'nu '+str(lo)+'-'+str(hi))
report(D[:,0]>=.02,'large')
for n in (7,8,9):
    report((D[:,0]>=.02)&np.array([int(r['n'])==n for r in rows]),'large '+str(n))
bad=np.loadtxt('../qutrit-far-sweep/failed_means.csv',delimiter=',')
report(np.isin(np.arange(len(D)),bad[:,0]),'frames with failed filtered averages')
print('min cost eigenvalue',D[:,9].min(),'below Hesse',np.sum(D[:,4]<(1+4*np.cos(np.pi/9))/6))
op=instance(False,1.e-9)
errs=[]
for file in sorted(Path('.').glob('low_*.npz')):
    d=np.load(file);X,p,v,A,m=d['X'],d['p'],d['v'],d['A'],d['m']
    assert np.linalg.norm(X.T@(p[:,None]*X.conj())-np.eye(3)/3)<1.e-9
    assert np.min(np.linalg.eigvalsh(A))>-1.e-6
    assert np.linalg.norm(np.einsum('tij,tj->ti',A,X))<1.e-7
    assert abs(m@np.trace(A,axis1=-1,axis2=-2)-1)<1.e-6
    J=np.array(list(combinations(range(len(p)),3)))
    w=abs(np.linalg.det(X[J]))**4*p[J].prod(1);w=w/w.sum()
    losses=[op.eval(A[j],np.ones(3))[0]for j in J]
    err=abs(1-3*(w@losses)-v)
    errs.append(err)
    assert err<1.e-6
print('single-triple replays',len(errs),'worst value discrepancy',max(errs))
other=Path('../qutrit-far-sweep/raw.npz')
if other.exists():
    x=np.load(other)['data'][::100]
    assert np.max(abs(x[:,3]-D[:,0]))<1.e-12
    print('all design defects match the filter screen')
