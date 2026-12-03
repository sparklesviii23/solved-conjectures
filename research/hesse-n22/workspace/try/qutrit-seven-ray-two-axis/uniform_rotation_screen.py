"""Float screen of saved configurations using the all-cost two-cap criterion."""
import itertools
import json
from pathlib import Path
import sys

import numpy as np


ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'qutrit-seven-ray-universal-075'))
from replay_search import reconstruct, unpack


def screen(rays, cut=11/12):
    triples = np.array(list(itertools.combinations(range(7), 3)))
    X = rays[:,triples].transpose(0,1,3,2)
    left, sigma, right = np.linalg.svd(X)
    starts = [left @ right]
    for k in range(3):
        i,j = (k+1)%3,(k+2)%3
        axis = X[:,:,:,k]
        pair = X[:,:,:,[i,j]]
        proj = pair-axis[:,:,:,None]*np.einsum('bti,btij->btj',axis.conj(),pair)[:,:,None,:]
        norm = np.linalg.norm(proj, axis=2)
        left,_,right = np.linalg.svd(proj/np.maximum(norm,1e-14)[:,:,None,:], full_matrices=False)
        start = np.zeros_like(X)
        start[:,:,:,k] = axis
        start[:,:,:,[i,j]] = left @ right
        starts.append(start)
    best = [[] for _ in rays]
    for n,start in enumerate(starts):
        g = start.conj().transpose(0,1,3,2) @ X
        for k in range(3):
            i,j = (k+1)%3,(k+2)%3
            si = 1-abs(g[:,:,k,i])**2-cut
            sj = 1-abs(g[:,:,k,j])**2-cut
            det = abs(g[:,:,i,i]*g[:,:,j,j]-g[:,:,j,i]*g[:,:,i,j])
            score = np.minimum.reduce([abs(g[:,:,k,k])**2-cut,si,sj,det+np.sqrt(np.maximum(si*sj,0))-cut])
            score = np.where(sigma[:,:,-1]>1e-10,score,-np.inf)
            choice = np.argmax(score,axis=1)
            for batch,it in enumerate(choice):
                best[batch].append((float(score[batch,it]),int(it),n,k))
    out = []
    for options in best:
        value,it,n,k = max(options)
        out.append(dict(score=value,triple=triples[it].tolist(),start=n,kept_column=k))
    return out


if __name__ == '__main__':
    data = reconstruct()
    result = screen(np.array([unpack(i['r']) for i in data]))
    rows = [dict(name=i['name'],**r) for i,r in zip(data,result)]
    (ROOT/'uniform_rotation_screen.json').write_text(json.dumps(rows,indent=2))
    print("FLOAT single rotation with three individual leakage bounds:",sum(r['score']>1e-10 for r in rows),"/",len(rows))
