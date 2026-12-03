from run import *
cs=cases(True);data={r['name']:r for path in ('results.jsonl','endpoint-results.jsonl') for r in map(json.loads,open(path))}
assert set(cs)==set(data)
for r in json.load(open('refined.json')):data[r['name']]['both']=r
scans=sorted((r for k,r in data.items() if 'endpoint' in cs[k]['groups']),key=lambda r:r['both']['v'])
assert sum(cs[r['name']]['groups'].count('endpoint') for r in scans)==3072
top=scans[:100];union=list({r['name']:r for r in [*top,*[r for r in data.values() if set(cs[r['name']]['groups'])&{'survivor','barrier','finalist'}]]}.values())
def desc(rows):
    a=np.array([r['both']['v'] for r in rows]);return dict(n=len(a),minimum=float(a.min()),median=float(np.median(a)),failures=int(sum(a<.75)),worst=min(rows,key=lambda r:r['both']['v'])['name'])
bins=[]
for lo,hi in [(0,.45),(.45,.55),(.55,.65),(.65,1.01)]:
    v=[r['both']['polar'] for r in union if lo<=r['both']['D']<hi]
    if v:bins.append([lo,hi,len(v),*np.quantile(v,[.25,.5,.75])])
out=dict(endpoints=desc(scans),lowest100=desc(top),requested_union=desc(union),overlap=sum('survivor' in cs[r['name']]['groups'] for r in top),bins=bins,cutoff=top[-1]['both']['v'],top100=[r['name'] for r in top])
Path('ranking.json').write_text(json.dumps(out,indent=2));print({k:v for k,v in out.items() if k!='top100'})
