import numpy as np,itertools,json
from pathlib import Path
p=Path(__file__).resolve().parent
f=np.load(p.parent/'qutrit-whole-frame-budget/cases.npz');i=list(f['names']).index('support/15')
r=f[f'{i}R'];m=np.load(p/'mix.npz')
def pair(v):return np.stack((v.real,v.imag),axis=-1).tolist()
rows=[]
for j,t in enumerate(itertools.combinations(range(len(r)),3)):
 u,_,vh=np.linalg.svd(r[list(t)].T)
 rows.append([[int(k),float(w),pair(u@vh if k==162 else m['vectors'][j,k])] for k,w in enumerate(m['w'][j]) if w>0])
(p/'certificate.json').write_text(json.dumps(dict(c=f[f'{i}c'].tolist(),r=pair(r),rows=rows)))
