"""Separate all witnesses W_i=s_i Q with one common rank-one projector Q."""
import json
from itertools import combinations
import numpy as np
from search_libraries import a, here
from build_partitions import partitions

triples = list(combinations(range(9), 3))
parts = np.array(partitions(triples))
triples_idx = np.array(triples)
subsets = ((np.arange(1,511)[:,None] >> np.arange(9)) & 1).astype(float)
size = subsets.sum(axis=1)
touch = (subsets[:,triples_idx].sum(axis=-1) > 0).astype(float)
def screen(rays):
    d = abs(np.linalg.det(rays[triples_idx]))**2
    mass = d[parts].prod(axis=1)
    m = np.bincount(parts.ravel(),weights=np.repeat(mass/mass.sum(),3),minlength=84)
    roofs = touch@m
    spectra = np.linalg.eigvalsh((subsets@a.outer(rays).reshape(9,9)).reshape(-1,3,3))[:,-1]
    rise = spectra-size/3
    upper = np.divide(roofs-size/3,rise,out=np.full_like(rise,np.inf),where=rise>1e-9)
    # Complements of at most two rays have an orthogonal direction and touch all triples.
    upper[(size==1)|(size>=7)] = np.inf
    i = upper.argmin()
    return float(upper[i]),np.flatnonzero(subsets[i]).tolist()

def run():
    rng = np.random.default_rng(102933)
    best = 2
    count = 0
    winner = None
    for start in range(20):
        if start<10:
            j=json.loads((here/f'joined-{start}.json').read_text())
            z=np.array(j['rays'])
            current = a.project(z[...,0]+1j*z[...,1])
        else:
            current = a.project(a.random_array(rng,(9,3),False))
        floor=2
        for k in range(80):
            trial=current if k==0 else a.perturb(current,rng,10**rng.uniform(-3,-.5),False)
            if trial is None: continue
            val,subset=screen(trial)
            count+=1
            if val<floor: floor=val;current=trial
            if val<best:
                best=val;winner=dict(v=val,subset=subset,rays=a.complex_data(trial))
    winner['count']=count
    (here/'subset-screen.json').write_text(json.dumps(winner,separators=(',',':')))
    print(count,best,winner['subset'])
if __name__=='__main__':run()
