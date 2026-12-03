"""Round the archived full SDP's primal slots for standalone rational replay."""
import itertools,json,sys
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'qutrit-disproof-hunt'))
from full_sdp import FullSDP,B
raw=np.array(json.loads((root/'case63.json').read_text())['frame'])
r=raw[:,:,0]+1j*raw[:,:,1]
S=FullSDP(5)
v,sol=S.solve(r[:,:,None]*r[:,None,:].conj(),details=True)
assert .79845<v<.79847
x=np.asarray(sol.x)
I=np.eye(3)
records=[]
def emit(labels,m,slots):
    if m<1e-5:return
    def encode(A):
        A=(1-1e-6)*A/m+1e-6*I/3
        vals=[A[0,0].real,A[1,1].real]+[q for i,j in itertools.combinations(range(3),2) for q in (A[i,j].real,A[i,j].imag)]
        return np.rint(np.array(vals)*1e10).astype('int64').tolist()
    records.append([labels,round(m*1e10),*[encode(o) for o in slots]])
for k,t in enumerate(S.tr):
    a=17*k;m=x[a]
    emit(t,m,[m*I/3+np.einsum('k,kij->ij',x[a+j:a+j+8],B[1:]) for j in (1,9)])
for k,(a,b) in enumerate(S.pr):
    j=S.oP+9*k;m=x[j];G=m*I/3+np.einsum('k,kij->ij',x[j+1:j+9],B[1:])
    emit((a,b,b),m,[G,(m*I-G)/2])
for i in range(5):
    m=x[S.oS+i];emit((i,i,i),m,[m*I/3]*2)
(root/'primal.json').write_text(json.dumps(records,separators=(',',':')))
print(len(records),v)
