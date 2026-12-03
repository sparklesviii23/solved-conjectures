"""Produce an explicit simulation after the three-row trace equalization."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'tilted-planted'))
from primal import simulate,np,json,gzip
r=np.zeros((6,3),complex)
for i in range(6):
    r[i,0]=1/np.sqrt(6)
    r[i,1+i//3]=np.exp(2j*np.pi*(i%3)/3)/np.sqrt(3)
data=dict(f=np.rint(np.stack((r.real,r.imag),axis=-1)*1e15).astype(int).tolist())
# Reuse the finite pricing oracle with a higher stopping visibility.
import inspect
src=inspect.getsource(simulate).replace('.794 if d==3','.810 if d==3').replace('.7932 if d==3','.805 if d==3')
ns=simulate.__globals__.copy();exec(src,ns);data['cert']=ns['simulate'](data)
assert data['cert']
(p/'equalize.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
print(data['cert']['v']/1e15)
