"""© 2026 Vlad-Andrei Pomirleanu. Geometric screens on predicted RNA."""
import numpy as np
from scipy.spatial import cKDTree

def coords(atom):
    return np.array([atom.pos.x,atom.pos.y,atom.pos.z])


def health(rs):
    # Convex ring faces are triangulated from their centroid.
    atoms=[{a.name:coords(a) for a in res if not a.element.is_hydrogen} for res in rs]
    xyz=np.array([p for r in atoms for p in r.values()])
    ids=np.repeat(np.arange(len(rs)),list(map(len,atoms)))
    pairs=cKDTree(xyz).query_pairs(2.0,output_type='ndarray')
    clashes=int((abs(ids[pairs[:,0]]-ids[pairs[:,1]])>1).sum())
    breaks=sum(np.linalg.norm(a["O3'"]-b['P'])>2.2 for a,b in zip(atoms,atoms[1:]))
    cycles=["C1' C2' C3' C4' O4'",'N1 C2 N3 C4 C5 C6','C4 C5 N7 C8 N9']
    bonds=[]
    rings=[]
    for i,r in enumerate(atoms):
        edges=set()
        for names in cycles:
            names=names.split()
            if all(x in r for x in names):
                rings.append((i,np.array([r[x] for x in names])))
                edges.update(tuple(sorted(x)) for x in zip(names,names[1:]+names[:1]))
        for x in ["C1' N9","C1' N1","C4' C5'","C5' O5'","O5' P","P OP1","P OP2","C3' O3'","C2' O2'",'C6 N6','C6 O6','C4 N4','C4 O4','C2 N2','C2 O2']:
            a,b=x.split()
            if a in r and b in r and np.linalg.norm(r[a]-r[b])<2:
                edges.add((a,b))
        bonds.extend((i,i,r[a],r[b]) for a,b in edges)
        if i and 'P' in r:
            bonds.append((i-1,i,atoms[i-1]["O3'"],r['P']))
    i,j,a,b=map(np.asarray,zip(*bonds))
    tree=cKDTree((a+b)/2)
    crosses=0
    for idx,poly in rings:
        center=poly.mean(0)
        cand=np.array(tree.query_ball_point(center,3.8),dtype=int)
        cand=cand[(i[cand]!=idx)&(j[cand]!=idx)]
        if not len(cand):
            continue
        p=a[cand,None,:]-center
        d=b[cand,None,:]-a[cand,None,:]
        e=poly-center
        f=np.roll(e,-1,axis=0)
        h=np.cross(d,f)
        det=(e*h).sum(-1)
        det[np.abs(det)<1e-10]=np.nan
        u=(p*h).sum(-1)/det
        q=np.cross(p,e)
        v=(d*q).sum(-1)/det
        t=(f*q).sum(-1)/det
        crosses+=int(((u>=0)&(v>=0)&(u+v<=1)&(t>0)&(t<1)).any(1).sum())
    return dict(clashes=clashes,breaks=int(breaks),crossings=crosses)
