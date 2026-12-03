"""Test a candidate uniform lower bound for the cost-dependent Givens improvement."""
from responses import *
def main():
    saved=json.loads((ROOT/'saved-costs.json').read_text())
    hard=json.loads((ROOT/'gpu-result.json').read_text())['hard']
    data={c['name']:c for c in saved}
    for h in hard:
        for t in ('cost','weighted_cost'):data['polish '+t+' '+h['name']]=h['geometry']
    rows=json.loads((ROOT/'saved-gpu.json').read_text())['rows']
    worst={};cache={}
    for row in rows:
        c=data[row['name']];r=unpack(c['r']);w=np.array(c['weights']);key=r.tobytes()
        if key not in cache:cache[key]=geometry(r)[:2]
        M,meta=cache[key];wt=np.array([np.prod(w[list(T)])*abs(np.linalg.det(r[list(T)].T))**2 for T in TS]);wt/=wt.sum()
        for stage in ('initial','refined'):
            for ca in ('cost','weighted_cost'):
                y=np.array(row[stage][ca]);field=M@y.ravel()
                den=np.array([2*(y[TS[t][a],0]+y[TS[t][b],0]) for t,k,a,b in meta])
                corr=np.divide(field[:,1]**2+field[:,2]**2,den,out=np.zeros(len(den)),where=den>0)
                lb=field[:,0]-field[:,3]+corr;real=field[:,0]+np.linalg.norm(field[:,1:],axis=-1)
                assert np.all(lb<=real+1e-10)
                norm=wt@np.array([sum(2*y[i,0] for i in T)/12 for T in TS])
                vals=dict(max=(lb.max(),real.max()),weighted=(wt@lb.reshape(35,12).max(1)/norm,wt@real.reshape(35,12).max(1)/norm))
                for kind,(q,g) in vals.items():
                    if kind not in worst or q<worst[kind]['quadratic']:
                        worst[kind]=dict(name=row['name'],stage=stage,cost_kind=ca,quadratic=q,G1=g,geometry=c,cost=y.tolist())
    (ROOT/'quadratic-test.json').write_text(json.dumps(worst,indent=2))
    print({k:(r['name'],r['quadratic'],r['G1']) for k,r in worst.items()})
if __name__=='__main__':main()
