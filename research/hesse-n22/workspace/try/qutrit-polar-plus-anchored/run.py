from solve import *
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import json
base=Path(__file__).resolve().parent.parent
def read(n):return json.loads((base/n).read_text())
def cases(all_endpoints=False):
    root='qutrit-three-ray-selflock/';z=np.load(base/root/'scan.npz')
    survivors=sorted((s for s in read(root+'distances.json') if s['full'] is not None),key=lambda s:s['full'])
    cases={};ids={}
    def add(name,r,w,group):
        ident=np.ascontiguousarray(r,dtype=complex).tobytes()
        key=ids.setdefault(ident,name);c=cases.setdefault(key,dict(r=r,w=w,groups=[]))
        c['groups'].append(group)
        return key
    top=set()
    for s in survivors:
        k,i=s['stage'],s['row'];name=add(f'scan-{k}-{i}',z['r'][k,i],z['w'][k,i],'survivor')
        if len(top)<100 and name not in top:top.add(name);cases[name]['groups'].append('top100')
    assert len(top)==100
    if all_endpoints:
        for k,stage in enumerate(z['r']):
            for i,r in enumerate(stage):
                add(f'scan-{k}-{i}',r,z['w'][k,i],'endpoint')
    finalists={a['certificate'] for a in read('qutrit-seven-ray-two-axis/fixed_cloud_index.json')}
    for s in read('qutrit-seven-ray-two-axis/fixed_records.json'):
        if s['name'] in finalists:
            a,b=np.array(s['r']);add(s['name'],a+1j*b,s['weights'],'finalist')
    s=read('qutrit-seven-ray-universal-075/library-barrier.json');z=np.array(s['z']);add('library-barrier',z[...,0]+1j*np.sqrt(3)*z[...,1],s['w'],'barrier')
    assert sum('finalist' in s['groups'] for s in cases.values())==37
    return cases
def job(item):
    key,c=item;res=dict(name=key,groups=c['groups'],both=solve(c['r']))
    if 'survivor' in c['groups'] or key=='library-barrier':res['pure']=solve(c['r'],False)
    return res
if __name__=='__main__':
    with ProcessPoolExecutor(6) as pool,open('results.jsonl','w') as f:
        for x in pool.map(job,cases().items(),chunksize=1):print(json.dumps(x),file=f,flush=True)
