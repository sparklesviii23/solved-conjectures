"""Cross-check CPU adversaries on the cloud GPU and further stress their neighborhoods."""
from rotation_gpu import *
def run():
    assert prior.device=='cuda' and 'RTX PRO 6000' in torch.cuda.get_device_name()
    source=json.loads((ROOT/'targeted-input.json').read_text())
    rows=[]; submitted=[]
    for i,c in enumerate(source):
        F,wt,P=fields([c])
        y=prior.ten(np.array([c['costs']]))
        rep=repeated(P,y,True).max().item()
        field=torch.einsum('btspclz,btlz->btspc',F,y[:,TRI])
        score=(field[...,0]+torch.linalg.vector_norm(field[...,1:],dim=-1)).flatten(2).amax(-1)
        full=score.max().item();weighted=(wt*score).sum().item()
        quad=responses(F,wt,y)[1].item()
        submitted.append(dict(name=c['name'],R=rep,g1=full,weighted_full=weighted,weighted_quadratic=quad))
        rows.append(c)
        for k in range(12):
            other=perturb(c,i*12+k,0)
            rows.append(dict(other,name=c['name']+'-neighbor-'+str(k),costs=c['costs']))
    print('DEVICE',torch.cuda.get_device_name(),torch.__version__,len(rows),flush=True)
    t0=time.monotonic();scores=[]
    for i in range(0,len(rows),32):scores.extend(cost_search(rows[i:i+32],450,.002))
    hard={r['name']:r for k in ('g1','weighted') for r in sorted(scores,key=lambda a:a[k])[:8]}
    by={r['name']:r for r in rows}
    out=dict(device=torch.cuda.get_device_name(),torch=torch.__version__,count=len(rows),seconds=time.monotonic()-t0,submitted=submitted,
             scores=[{k:v for k,v in r.items() if not k.endswith('cost')} for r in scores],hard=[dict(geometry=by[n],**r) for n,r in hard.items()])
    (ROOT/'targeted-results.json').write_text(json.dumps(out,separators=(',',':')))
    print('TARGETED_DONE',len(rows),out['seconds'],min(r['g1'] for r in scores),min(r['weighted'] for r in scores),flush=True)
    print('TARGETED_SUBMITTED',min(r['weighted_full'] for r in submitted),flush=True)
if __name__=='__main__':run()
