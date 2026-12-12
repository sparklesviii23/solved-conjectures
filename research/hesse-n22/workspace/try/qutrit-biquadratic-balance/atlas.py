"""Recheck the earlier 10,515 frames after exact balancing."""
from interpolate import *
import csv
def scan(fn,output):
    prior.generators=fn
    out={}
    for b in range(4,11):
        ids=[i for i in prior.rows if int(prior.rows[i]['n'])==b]
        for k in range(0,len(ids),72):
            sub=ids[k:k+72]
            r,w=map(np.stack,zip(*(prior.frame(i) for i in sub)))
            z=prior.stress(r,w)
            out.update(zip(sub,z))
        if ids:print('finished n',b,'count',len(ids),flush=True)
    for label,ids in [('all',list(out)),('base',[i for i in out if not i.startswith('X')])]+[
            (zone,[i for i in out if i.startswith('X%02d-'%k)]) for k,zone in enumerate(prior.ZONES)]:
        z=np.array([out[i] for i in ids])
        print(label,len(ids),'fail counts >1e-8',np.sum(z>[1.e-8,1.e-8,prior.alpha+1.e-8,1.e-8,1.e-8],axis=0),
              'max',z.max(0))
    assert len(out)==len(prior.rows)
    assert max(max(x[:2]) for x in out.values())<1.e-8
    with open(output,'w') as f:
        print('id,local_balance,frame_balance,peak_leak,trace1_loss,ratio_loss',file=f)
        for i in prior.rows:print(i,*out[i],sep=',',file=f)
if __name__=='__main__':scan(generators,'atlas.csv')
