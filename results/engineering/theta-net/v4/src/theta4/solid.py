# (c) 2026 Vlad-Andrei Pomirleanu
"""Physical reference cells, topological spring graph and unrelaxed coordinates."""
import gzip,zipfile,re
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import gemmi
from theta4.geometry import *
from seal import require_test

ORDERS=(4096,32768,131072,262144)
LENGTH={(6,6):1.545,(8,14):1.62,(1,8):.975,(14,14):2.355,(11,17):2.82}
def cell(name,n):
    if name not in ('diamond','silica','halite'):raise ValueError('Cell')
    if name=='silica':
        with zipfile.ZipFile('data/silica.zip') as archive:
            block=gemmi.cif.read_string(archive.read('silica_final_structures/silica_b3lyp_24oh.cif')).sole_block()
    else:block=gemmi.cif.read('data/'+name+'.cif').sole_block()
    crystal=gemmi.make_small_structure_from_block(block)
    atoms=crystal.get_all_unit_cell_sites()
    z=ids([s.element.atomic_number for s in atoms])
    basis=np.asarray([[s.fract.x,s.fract.y,s.fract.z] for s in atoms])%1.
    m=int(np.ceil((n/len(atoms))**(1/3)))
    while m**3*len(z)<n:m+=1
    trans=np.indices((m,m,m)).reshape(3,-1).T
    frac=(trans[:,None,:]+basis).reshape(-1,3)
    a=np.asarray(crystal.cell.orth.mat)
    y=frac@a.T
    z=np.tile(z,len(trans))
    return crop(y,z,n)
def amorphous():
    require_test()
    with gzip.open('data/aSi.xyz.gz','rb') as f:
        n=int(f.readline().strip());header=f.readline().decode('ascii','replace')
        if n!=1000000:raise ValueError('Atom count')
        line=f.readline()
        words=line.split()
        match=re.search(r'Properties=([^\s]+)',header)
        start=0
        if match:
            a=match.group(1).strip('"').split(':')
            for i in range(0,len(a),3):
                if a[i].lower() in ('pos','positions','position'):break
                start+=int(a[i+2])
            if start+3>len(words):start=0
        if not match:
            # Standard XYZ uses an element symbol or atomic number before the
            # three positions. A bare three-column record is also admissible.
            if len(words)>=4:start=1
            if len(words)>=5 and words[1].lower()==b'si':start=2
        if start+3>len(words):raise ValueError('Position layout')
        data=np.empty((n,3),'f')
        data[0]=[float(t) for t in words[start:start+3]]
        data[1:]=np.loadtxt(f,dtype='f',usecols=(start,start+1,start+2),max_rows=n-1)
    if not np.isfinite(data).all() or np.any(np.ptp(data,axis=0)<40.):raise ValueError('Cell coordinates')
    return data,np.full(n,14,'i')
def crop(y,z,n,return_index=False):
    shift=(y.min(0)+y.max(0))*.5
    k=np.maximum(np.ptp(y,axis=0),1.e-3)
    radius=np.abs((y-shift)/k).max(axis=1)
    ix=np.argpartition(radius,n-1)[:n]
    ix.sort()
    if return_index:return vec(y[ix]),ids(z[ix]),ids(ix)
    return vec(y[ix]),ids(z[ix])
def bonds(y,z):
    keys=np.zeros(32*32,'f')
    for (a,b),length in LENGTH.items():keys[a*32+b]=keys[b*32+a]=length
    maximum=1.225*max(d for (a,b),d in LENGTH.items() if a in z and b in z)
    ab=cKDTree(y).query_pairs(maximum,output_type='ndarray')
    a=ids(ab[:,0]);b=ids(ab[:,1])
    ideal=keys[z[a]*32+z[b]]
    mask=dist(y,a,b)<1.225*ideal
    return edges(a[mask],b[mask],ideal[mask])
def angular(n,z,bond):
    import scipy.sparse as sp
    # Infer the second shell solely from the observed bond graph and element types.
    a=sp.coo_matrix((bond.d,(bond.a,bond.b)),shape=(n,n)).tocsr()
    a=a+a.T
    h=np.diff(a.indptr)
    rows=[]
    for j in range(1,min(9,int(h.max()))):
        i=np.flatnonzero(h>j)
        for u in range(j):
            p=a.indptr[i]+u;q=a.indptr[i]+j
            left=a.data[p];right=a.data[q]
            cos=np.where(z[i]==8,-.72,np.where((z[i]==11)|(z[i]==17),0.,-1/3))
            target=np.sqrt(left*left+right*right-2.*left*right*cos)
            rows.append(edges(a.indices[p],a.indices[q],target,.13))
    return join(*rows)
def load(name,n,raw=None):
    if name=='aSi':
        require_test()
        y,z,source_index=crop(*(raw if raw is not None else amorphous()),n,return_index=True)
    else:
        y,z=cell(name,n)
        source_index=ids(np.arange(n))
    bond=bonds(y,z)
    if len(bond)<n//2:raise ValueError('Disconnected cell')
    far=angular(n,z,bond)
    from scipy.ndimage import map_coordinates
    rng=np.random.default_rng(8150+n)
    # A smooth displacement and an independent site perturbation. No reference distances.
    scale=(y-y.min(0))/np.maximum(np.ptp(y,axis=0),.1)
    u=vec(np.stack([map_coordinates(rng.normal(size=(6,6,6)),(scale*5).T,order=2,mode='nearest') for _ in range(3)],1))
    start=centre(y+.11*rng.standard_normal(y.shape,dtype='f')+.055*u)
    info=np.zeros((n,8),'f')
    for j,key in enumerate((1,6,8,11,14,17)):info[:,j]=z==key
    info[:,6]=z;info[:,7]=np.bincount(np.r_[bond.a,bond.b],minlength=n)
    o=Observed('M3',name,info,np.zeros(n,'i'),bond,far,float(np.median(bond.d)),start,dict(elements=z,source_index=source_index))
    return o,Reference(y)
def locate(o):
    x=relax(o.start,join(o.local,o.far),18,.97,.031,.18)
    return centre(x),dict(initial_stress=energy(o.start,o.local),relaxed_stress=energy(x,o.local))
