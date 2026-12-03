"""Rebuild effects from positive masses and physical plane splits, after pruning solver dust."""
from run import cases
from solve import *
import json
from pathlib import Path
cs=cases(True);rows=list(map(json.loads,open('results.jsonl')))
top=set(json.load(open('ranking.json'))['top100']);rows.extend(r for r in map(json.loads,open('endpoint-results.jsonl')) if r['name'] in top)
for a in json.load(open('refined.json')):
    next(row for row in rows if row['name']==a['name'])['both']=a
results=[]
for row in rows:
    record=dict(name=row['name'])
    for which in ('both','pure'):
        if which not in row:continue
        h,tr,keys,*_=build(cs[row['name']]['r'],which=='both');x=np.array(row[which]['x']);best=-1
        for threshold in [0,1e-10,1e-8,1e-7,1e-6,1e-5,1e-4]:
            z=x.copy();z[:35]*=z[:35]>threshold
            if keys:
                b=z[35:].reshape(-1,4);b[b[:,0]<=threshold]=0
                ratio=np.minimum(1,b[:,0]/np.maximum(1e-200,np.linalg.norm(b[:,1:],axis=1)))
                b[:,1:]*=ratio[:,None]
            mass=np.round(tr,10)@z;active=mass>0;leak=h@z
            vis=1-3*np.max((leak[:,0]+np.linalg.norm(leak[:,1:],axis=1))[active]/mass[active]);best=max(best,vis)
        record[which]=best
    results.append(record)
Path('replay.json').write_text(json.dumps(results))
for k in ('both','pure'):print(k,min((a[k],a['name']) for a in results if k in a))
print('pure survivor worst',min((a['pure'],a['name']) for a in results if a['name'].startswith('scan') and 'pure' in a))
