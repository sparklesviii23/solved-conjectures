"""Re-evaluate the saved endpoints and finite cuts only."""
from powers import *
import csv,collections
import homogeneous as h
import equal as e
def run():
    table=list(csv.DictReader(open("double/report.csv")))
    assert len(table)==len({x['id']for x in table})==33
    print('statuses',dict(collections.Counter(x['status']for x in table)))
    mx=-1.;err=0.
    for row in table:
        t=np.load('double/'+row['id']+'.npz')
        f,r,u,A,s,T=val(t['z'],2.,float(t['power']),float(t['delta']),tol=3.e-10,ret=True)
        mx=max(mx,f)
        err=max(err,abs(f-float(row['final'])),np.linalg.norm(r.T@(u[:,None]*r.conj())-I),np.linalg.norm(A@r[...,None]),np.max(abs(tr(A)-1)))
    print('endpoints',len(table),'maximum',mx,'data residual',err)
    assert err<2.e-6
    for key in ['pilot','quadratic']:
        t=np.load(key+'.npz')
        R=t['R'][t['J']];C=t['X'];alpha=float(t['alpha'])
        f=h.packed if key=='pilot' else e.augmented
        g=np.r_[tuple(f(R[i:i+100],C[i:i+100],tuple(t['opts']))[0]@t['z'] for i in range(0,len(R),100))]
        v=g+alpha*t['w'][t['J']]-t['b']
        print(key,'cuts',len(C),'minimum stored-cut slack',v.min(),'finite fit visibility',1-3*alpha)
        assert v.min()>-2.e-6
if __name__=="__main__":run()
