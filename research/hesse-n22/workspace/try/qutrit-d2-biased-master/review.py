"""Reprice all saved endpoints. No optimizer is invoked except the per-triple cone oracle."""
from oracle import *
import csv
def review():
    results=[]
    for tag in ['first','random','floors']:
        rows=list(csv.DictReader(open(tag+'/report.csv')))
        for x in rows:
            d=np.load(tag+'/'+x['id']+'.npz')
            r,u,A,s=[d[k]for k in ('r','u','A','s')]
            assert abs(sum(u)-3)<1.e-10 and np.linalg.norm(r.T@(u[:,None]*r.conj())-I)<1.e-10
            assert np.max(abs(np.einsum('ijk,ik->ij',A,r)))<2.e-8
            assert np.linalg.eigvalsh(A)[:,1].min()>float(d['delta'])-1.e-8
            assert np.max(abs(A.trace(axis1=-2,axis2=-1)-1.))<1.e-9
            p=float(d['power']);mode=str(d['mode'])
            f,T=values(r,u,A,s,mode,p,1.e-10,True)
            gap=abs(f-float(d['f']))
            J,D,raw,z,W,R,S,a=T
            norm=raw.sum()if mode!='E'else raw@S
            checks=summary(A,T)
            results.append([x['id'],int(x['n']),mode,p,float(d['delta']),int(x['status']),f,norm*f,gap,*checks[:5]])
    print('endpoints',len(results))
    assert len(results)==237
    with open('review.csv','w')as fp:
        fp.write('id,n,mode,power,floor,status,normalized,raw,reprice,weights,psd,second,resolution,objective\n')
        for q in results:fp.write(','.join(map(str,q))+'\n')
    for mode in ['M','N','E']:
        for p in (1.5,2.,2.5):
            H=[x for x in results if x[2]==mode and x[3]==p]
            print(mode,p,'total',len(H),'above 2e-6',sum(x[6]>2.e-6 for x in H),'max',max(x[6] for x in H),'abnormal',sum(x[5]==2 for x in H))
    print('largest change, weight, negativity, second, identity, objective',np.max(np.abs(np.array([x[8:]for x in results])),0))
    assert max(x[8] for x in results)<2.e-6
if __name__=="__main__":review()
