"""Verify the stored endpoints. All tests are numerical."""
from adversary import *
import csv,collections
def compare():
    table=list(csv.DictReader(open('complete/report.csv')))
    assert len(table)==len({r['id']for r in table})==81
    groups=collections.defaultdict(list);err=0.;worst=0.
    for row in table:
        z=np.load('complete/'+row['id']+'.npz')
        r=z['r'];u=z['u'];A=z['A'];k=float(z['power']);d=float(z['delta'])
        err=max(err,np.linalg.norm(r.T@(u[:,None]*r.conj())-I),np.linalg.norm(A@r[...,None]),np.max(abs(tr(A)-1)),d-np.linalg.eigvalsh(A)[:,1].min())
        f=values(r,u,A,None,'M',k,tol=2.e-10)
        worst=max(worst,abs(f-float(row['final'])))
        groups[d,k].append((f,row['id']))
    print('optimizer statuses',dict(collections.Counter(x['status'] for x in table)))
    print('frame and costs residual',err,'score residual',worst)
    assert err<1.e-7 and worst<2.e-6
    for a,l in sorted(groups.items()):print(a,'above 2e-6',sum(f>2.e-6 for f,i in l),'of',len(l),'largest',max(l))
    for k in [1.5,2,2.5]:
        q=np.load('mode'+str(k)+'.npz')
        print('power',k,'largest quadratic coefficient',np.linalg.eigvalsh(q['H'])[-1])
if __name__=="__main__":compare()
