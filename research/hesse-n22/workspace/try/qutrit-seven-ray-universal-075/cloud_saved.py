"""Evaluate and optimize the actual archived costs, with higher precision cost polish."""
from cloud_search import *
def run():
    assert device=='cuda' and 'RTX PRO 6000' in t.cuda.get_device_name()
    data=json.loads((ROOT/'saved-costs.json').read_text())
    hard=json.loads((ROOT/'gpu-result.json').read_text())['hard']
    for h in hard:
        for q in ('cost','weighted_cost'):
            data.append(dict(h['geometry'],name='polish '+q+' '+h['name'],costs=h[q]))
    out=[];t0=time.monotonic()
    for i in range(0,len(data),16):
        batch=data[i:i+16];initial=evaluate(batch,0);refined=evaluate(batch,500)
        out.extend([dict(name=a['name'],initial=a,refined=b) for a,b in zip(initial,refined)])
    report=dict(count=len(out),device=t.cuda.get_device_name(),seconds=time.monotonic()-t0,rows=out)
    (ROOT/'saved-gpu.json').write_text(json.dumps(report,separators=(',',':')))
    import zipfile
    with zipfile.ZipFile(ROOT/'seven-saved-costs-result.zip','w',zipfile.ZIP_DEFLATED) as z:z.write(ROOT/'saved-gpu.json','saved-gpu.json')
    print('ARCHIVED_SEARCH_DONE',len(out),report['seconds'],flush=True)
if __name__=='__main__':run()
