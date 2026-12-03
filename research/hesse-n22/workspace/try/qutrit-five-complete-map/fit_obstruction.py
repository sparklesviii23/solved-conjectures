"""Find rational duals for each four-ray deletion of a challenging physical frame."""
import json,sys,itertools
from fractions import Fraction as F
from pathlib import Path
import numpy as np, cvxpy as cp
from obstruction import cell_geometry,KEYS,check_proof
from enclose import S
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'qutrit-disproof-hunt'))
from full_sdp import FullSDP,B
sdp=FullSDP(4)
pick=next(r for r in json.loads((root/'alt.json').read_text())['scouts'] if r['k']==10)
shape=list(map(F,pick['shape']));shape[0]+=F(1,250)
scales=10**8
def six(M):
 return [int(round(float(M[i,j])*scales)) for i,j in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))]
def mat(v):
 a,b,c,x,y,z=v;return np.array([[a,x,y],[x,b,z],[y,z,c]])
_,_,data=cell_geometry(shape,pick['angles'])
rec={'shape':list(map(str,shape)),'angles':pick['angles'],'upper_levels':[],'dual':[]}
for d,E in data:
    e=np.array([mat([(a.l+a.h)/(2*S) for a in row]) for row in E])
    b,sol=sdp.solve(e,details=True)
    coef=np.reshape(sol.z[:27],(3,9))
    Y=np.concatenate((-np.einsum('nk,kij->nij',coef,B).real,np.zeros((1,3,3))))
    assert np.einsum('nij,nji->',Y,e-np.trace(e,axis1=-2,axis2=-1)[:,None,None]*np.eye(3)/3)>0
    Y=np.rint(Y*scales)/scales
    H=cp.Variable((3,3),symmetric=True);eta=cp.Variable(3)
    pars=[cp.Parameter((3,3),symmetric=True) for i in range(3)]
    problem=cp.Problem(cp.Minimize(cp.trace(H)+cp.sum(eta)),[cp.trace(H)==0]+[H+eta[i]*np.eye(3)-pars[i]>>0 for i in range(3)])
    blocks=[]
    for triple in KEYS:
        for i,j in enumerate(triple):pars[i].value=Y[j]
        problem.solve(solver='CLARABEL')
        blocks.append([six(H.value+1e-5*np.eye(3)),[int(round(x*scales)) for x in eta.value]])
    rec['upper_levels'].append(str(F(int(np.ceil(b*1000))+1,1000)))
    rec['dual'].append({'scores':[six(y) for y in Y],'blocks':blocks})
value=check_proof(rec)
(root/'obstruction.json').write_text(json.dumps(rec,separators=(',',':'))+'\n')
print('upper deletion bounds',rec['upper_levels'],'overhead lower bound',float(value))
