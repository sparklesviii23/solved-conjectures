"""Fit a simulator that chooses three bases and assigns every label exactly once."""
from itertools import combinations, permutations
import gzip
import json
import sys
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from build_joined import here, simplex


def partitions(triples):
    labels = set(range(9))
    return [(i, j, triples.index(tuple(sorted(labels-set(x)-set(y)))))
            for i, x in enumerate(triples) if 0 in x
            for j, y in enumerate(triples) if set(x).isdisjoint(y)
            and min(labels-set(x)) in y]


def coordinates(projectors):
    off = projectors[..., [0, 0, 1], [1, 2, 2]]
    return np.concatenate((projectors[..., [0, 1], [0, 1]].real, off.real, off.imag), axis=-1)


def run(fixed_volume=False):
    data = json.loads(gzip.decompress((here/'joined-certificate.json.gz').read_bytes()))
    fit = json.loads(gzip.decompress((here/'adaptive-certificate.json.gz').read_bytes()))
    denom = data['denom']
    def decode(encoded, den):
        z = np.asarray(encoded, dtype=float)/den
        return z[..., 0]+1j*z[..., 1]

    vectors = [row['vectors'] for row in data['library']] + [row['free'] for row in fit['clocks'] if 'free' in row]
    cols = np.array([np.linalg.qr(decode(z, denom).T, mode='complete')[0].T for z in vectors])
    basis_coords = coordinates(cols[..., :, None]*cols[..., None, :].conj())
    rays = decode(data['rays'], data['rays_denom'])
    rays /= np.linalg.norm(rays, axis=1)[:, None]
    origin = coordinates(np.eye(3)/3)
    target = coordinates(rays[:, :, None]*rays[:, None, :].conj())-origin
    triples = list(combinations(range(9),3))
    partitions_list = partitions(triples)
    assignments = np.array([p for t in triples for p in permutations(t)])
    count = len(assignments)
    basis_count = len(vectors)
    assignments_count = count*basis_count
    part_start = assignments_count
    last = part_start+len(partitions_list)
    rows, cols_eq, vals = [], [], []
    def block(row, col, val):
        r,c,v = np.broadcast_arrays(row,col,val)
        rows.extend(r.ravel()); cols_eq.extend(c.ravel()); vals.extend(v.ravel())

    # Each label receives one conditional projector. Subtract I/3 from every projector.
    ids = np.arange(assignments_count).reshape(basis_count, count)
    for slot in range(3):
        mask = assignments[:,slot]<8
        block(8*assignments[mask,slot][None,:,None]+np.arange(8),
              ids[:,mask,None],(basis_coords[:,slot]-origin)[:,None,:])
    block(64+np.arange(count)[None,:]//6, ids, 1)
    block(64+np.array(partitions_list), part_start+np.arange(len(partitions_list))[:,None], -1)
    block(148,part_start+np.arange(len(partitions_list)),1)
    block(np.arange(64),last,-target[:8].ravel())
    mat = sparse.coo_matrix((vals,(rows,cols_eq)),shape=(149,last+1)).tocsc()
    rhs=np.zeros(149);rhs[-1]=1
    objective=np.zeros(last+1);objective[-1]=-1
    bounds = (0,None)
    if fixed_volume:
        volumes = abs(np.linalg.det(rays[np.array(triples)]))**2
        mass = np.prod(volumes[np.array(partitions_list)],axis=1)
        mass /= sum(mass)
        bounds = np.empty((last+1,2))
        bounds[:,0] = 0
        bounds[:,1] = np.inf
        bounds[part_start:last,:] = mass[:,None]
    opt=linprog(objective,A_eq=mat,b_eq=rhs,bounds=bounds,method='highs-ipm')
    if not opt.success: raise ValueError(opt.message)
    print('balanced partition visibility',opt.x[-1],flush=True)
    chosen = np.flatnonzero(opt.x[part_start:last]>1e-12)
    part_probs = simplex(opt.x[part_start+chosen],denom)
    selected = [[list(partitions_list[p]),w] for p,w in zip(chosen,part_probs)]
    active_triples = sorted({t for part,weight in selected for t in part})
    choices = {}
    weights = opt.x[:assignments_count].reshape(basis_count,84,6)
    for t in active_triples:
        b,order = np.where(weights[:,t,:]>1e-12)
        probs = simplex(weights[b,t,order],denom)
        choices[t] = [[int(k),assignments[6*t+j].tolist(),p] for k,j,p in zip(b,order,probs)]
    used=sorted({b for items in choices.values() for b,labels,p in items})
    for items in choices.values():
        for item in items: item[0]=used.index(item[0])
    result=dict(denom=denom,bases=[vectors[i] for i in used],partitions=selected,choices=choices,
                visibility=str(int(opt.x[-1]*10**10))+'/10000000000')
    filename = 'volume-proposal.json.gz' if fixed_volume else 'partition-certificate.json.gz'
    (here/filename).write_bytes(gzip.compress(json.dumps(result,separators=(',',':')).encode(),mtime=0))
    print(len(used),'distinct bases,',len(selected),'partitions')
if __name__=='__main__':run('--volume' in sys.argv)
