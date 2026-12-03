"""Pack archived physical tuples; keep the per-cost provenance to reproduce the maximizers."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
prev=out.parent/'qutrit-conditional-parseval-lp'
sys.path.insert(0,str(out.parent/'qutrit-core4-proof'))
from pg import lift
arrays={}; seen=set(); names=[]
def add(name,c,R,Y):
    c,R,Y=np.asarray(c),np.asarray(R,dtype=complex),np.asarray(Y,dtype=complex)
    Y=Y/np.sum(c*Y.trace(axis1=1,axis2=2).real)
    key=hashlib.sha256(c.tobytes()+R.tobytes()+Y.tobytes()).digest()
    if key in seen:return
    seen.add(key); names.append(name)
    for k,v in zip('cRY',(c,R,Y)): arrays[f'{len(names)-1}{k}']=v
f=np.load(prev/'cases.npz')
for k in f.files:
    if k.endswith('.c'):add(k[:-2],*[f[k[:-1]+v] for v in 'cRY'])
for folder in ('seed20','rtx25'):
    for path in sorted((prev/folder).glob('*-*.json')):
        for k,r in json.loads(path.read_text()).items():
            add(folder+'/'+k,r['c'],*[np.array(r[v][0])+1j*np.array(r[v][1]) for v in 'RY'])
base=out.parent/'qutrit-irreducible-g1'
for n in [4,5,6,7,8,9,10,12]:
    for j,r in enumerate(json.loads((base/f'n{n}.json').read_text())):
        R=np.array(r['re'])+1j*np.array(r['im'])
        for rule,(_,y) in r['rules'].items():add(f'n{n}/{j}/{rule}',r['c'],R,lift(R,y))
    for fn in ('final','binary'):
        for rule,r in json.loads((base/f'{fn}{n}.json').read_text())['winners'].items():
            R=np.array(r['re'])+1j*np.array(r['im'])
            add(f'{fn}{n}/{rule}',r['c'],R,lift(R,r['y']))
f=np.load(out.parent/'qutrit-completion-audit/layouts.npz')
for k in f.files:
    if k.endswith('_c'):add('completion/'+k[:-2],*[f[k[:-1]+v] for v in 'cRY'])
f=np.load(out.parent/'qutrit-completion-audit/support.npz')
for k in f.files:
    if k.endswith('_c') and len(f[k])>3:add('support/'+k[:-2],*[f[k[:-1]+v] for v in 'cRY'])
np.savez_compressed(out/'cases.npz',names=names,**arrays)
print(len(names))
