"""Independent optimization of all five four-ray deletions on the difficult frames."""
from pathlib import Path
import math,json,sys
from fractions import Fraction as F
import numpy as np
from chart import rows
from fibres import phase_grid
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'qutrit-disproof-hunt'))
from full_sdp import FullSDP
solver=FullSDP(4)
phase=phase_grid(16)
def probe(shape,i,j):
 a,b=np.array(rows(list(map(float,shape)),math.sqrt)).transpose(1,0,2)
 r=a+np.array([complex(*phase[q]) for q in (i,i,0,j,j)])[:,None]*b
 e=r[:,:,None]*r[:,None,:].conj()
 assert np.max(abs(sum(e)-np.eye(3)))<1e-10
 c=np.trace(e,axis1=-2,axis2=-1).real;P=e/c[:,None,None]
 t=np.einsum('iab,jba->ij',P,P).real;rr=np.sqrt(1-c);g=1/rr-1
 pr=rr*(1+rr);pr/=sum(pr);white=np.zeros(5);levels=[]
 for l in range(5):
    idx=np.arange(5)!=l;A=np.eye(3)+g[l]*P[l];D=A@e[idx]@A
    b=solver.solve(D);levels.append(b)
    white[idx]+=pr[l]*((1/b-1)*np.trace(D,axis1=-2,axis2=-1).real/c[idx]+3*g[l]**2*t[l,idx])
 return {'deletions':levels,'white':white.tolist(),'overhead':sum(c*white)/3+sum(c*np.maximum(0,1-1/(3*white)))}
if __name__=='__main__':
 data=json.loads((p/'alt.json').read_text());result=[]
 for row in data['scouts']:
    shape=list(map(F,row['shape']))
    for i,j in [row['angles'],[0,0],[4,4],[4,12]]:
        result.append(dict(k=row['k'],shape=row['shape'],ij=[i,j],**probe(shape,i,j)))
 (p/'optimized-deletions.json').write_text(json.dumps(result,indent=2))
 w=max(result,key=lambda r:r['overhead'])
 print('count',len(result),'worst',w,'above target overhead',sum(r['overhead']>1/3 for r in result))
