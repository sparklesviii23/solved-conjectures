"""Reconstruct every GPU geometry, independently check its weights and unrestricted lock."""
from seeds import *
from lock import Lock
from multiprocessing import Pool
def reconstruct():
    base=json.loads((ROOT/'seeds.json').read_text());result=json.loads((ROOT/'gpu-result.json').read_text())
    scores=result['scores'];cases=list(base);rng=np.random.default_rng(SEED);offset=0
    by={r['name']:r for r in cases};batch=list(base)
    for k in range(3):
        part=scores[offset:offset+len(batch)];offset+=len(batch)
        assert [x['name'] for x in part]==[x['name'] for x in batch]
        if k==2:break
        names=list(dict.fromkeys([x['name'] for x in sorted(part,key=lambda a:a['pay'])[:5]]+
                                 [x['name'] for x in sorted(part,key=lambda a:a['weighted_margin'])[:5]]))
        batch=[]
        for name in names:
            c=by[name];r=unpack(c['r']);w=np.array(c['weights'])
            for j in range(8):
                amp=(.001,.005,.025,.08)[j%4]/(1+k)
                z=unit(r+amp*(rng.normal(size=r.shape)+1j*rng.normal(size=r.shape)))
                e,u=np.linalg.eigh(np.einsum('i,ij,ik->jk',w,z,z.conj()))
                A=(u*np.sqrt(np.clip(e,e[-1]/2,e[-1])/e))@u.conj().T
                z=z@A.T;n=np.linalg.norm(z,axis=1);z/=n[:,None];nw=w*n*n;nw/=nw.sum()
                b=dict(name=f'r{k}-{name}-{j}',r=pack(z),weights=nw.tolist());by[b['name']]=b;batch.append(b)
        cases+=batch
    assert offset==len(cases)==len(scores)
    for h in result['hard']:
        r=unpack(by[h['name']]['r']);assert np.max(abs(r-unpack(h['geometry']['r'])))<3e-12
    return cases
def evaluate(c):
    r=unpack(c['r']);w=np.array(c['weights']);assert min(w)>=0 and abs(w.sum()-1)<1e-8
    e=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',w,r,r.conj()));assert 0<e[0] and e[-1]<=(2+3e-7)*e[0]
    lk=Lock(7);lk.prepare(r);s=lk.solve((1-.79314)/3);assert str(s.status) in ('Solved','AlmostSolved')
    row=dict(name=c['name'],witness_cond=e[-1]/e[0],margin_at_079314=s.x[-1])
    if s.x[-1]<1e-8:row['value']=lk.best(r,.74,.80,20)[0]
    return row
if __name__=='__main__':
    data=reconstruct()
    with Pool(4) as p:rows=list(p.imap_unordered(evaluate,data))
    (ROOT/'all-unrestricted.json').write_text(json.dumps(sorted(rows,key=lambda r:r['name']),separators=(',',':')))
    print('float full',len(rows),min((r['value'],r['name']) for r in rows if 'value' in r))
