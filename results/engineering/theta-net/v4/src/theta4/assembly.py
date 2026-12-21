# (c) 2026 Vlad-Andrei Pomirleanu
"""Observed covalent connectivity and sparse range acquisition on cellular assemblies."""
from dataclasses import dataclass
from functools import lru_cache
import gemmi
import numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
from theta4.geometry import *
from seal import require_test

SPLIT={'train':['1AON','1XCK'],'validation':['3WU2'],'test':['7K00','4V88']}
SYMBOLS='ARNDCQEGHILKMFPSTWYV'
@dataclass
class Unit:
    name:str
    chain:int
    seq:int
    kind:int
    symbol:int
    atoms:dict
    rep:int
    prev:bool
@dataclass
class Structure:
    name:str
    units:list
    x:np.ndarray
    element:np.ndarray
    owner:np.ndarray
    seqs:list
    assembly:str
    labels:list

@lru_cache(None)
def template(name):
    p=Path('data')/('unit_'+name+'.cif')
    if not p.exists():return {},[]
    b=gemmi.cif.read(str(p)).sole_block()
    pos={}
    for row in b.find('_chem_comp_atom.',['atom_id','pdbx_model_Cartn_x_ideal','pdbx_model_Cartn_y_ideal','pdbx_model_Cartn_z_ideal']):
        try:pos[row.str(0)]=np.array([float(c) for c in list(row)[1:]])
        except ValueError:pass
    links=[]
    for row in b.find('_chem_comp_bond.',['atom_id_1','atom_id_2']):
        a,c=row.str(0),row.str(1)
        if a in pos and c in pos:links.append((a,c,float(np.linalg.norm(pos[a]-pos[c]))))
    return pos,links

def read(name):
    if name not in SPLIT['train']+SPLIT['validation']:require_test()
    if name not in sum(SPLIT.values(),[]):raise ValueError("Assembly")
    s=gemmi.read_structure('data/'+name+'.cif.gz')
    if s.assemblies:
        best=None;key=None
        for assembly in s.assemblies:
            m=gemmi.make_assembly(assembly,s[0],gemmi.HowToNameCopiedChain.AddNumber)
            if best is None or m.count_atom_sites()>best.count_atom_sites():best=m;key=assembly.name
        model=best
    else:model=s[0];key='deposited'
    coords=[];elements=[];units=[];owner=[];seqs=[]
    for ci,chain in enumerate(model):
        last=None;seq={1:[],2:[]}
        for r in chain:
            if r.is_water():continue
            tab=gemmi.find_tabulated_residue(r.name)
            kind=0
            if r.entity_type==gemmi.EntityType.Polymer:
                if tab.is_amino_acid():kind=1
                elif tab.is_nucleic_acid():kind=2
            active={}
            for atom in r:
                if atom.element.is_hydrogen:continue
                old=active.get(atom.name)
                if old is None or old.occ<atom.occ:active[atom.name]=atom
            if not active:continue
            ix={}
            for label,atom in active.items():
                ix[label]=len(coords)
                owner.append(len(units));elements.append(atom.element.atomic_number)
                coords.append((atom.pos.x,atom.pos.y,atom.pos.z))
            symbol=tab.one_letter_code.upper() if kind else 'X'
            if kind:seq[kind].append(symbol if symbol.isalpha() else 'X')
            code=(SYMBOLS.find(symbol) if kind==1 else 20+'ACGU'.find(symbol) if kind==2 else 25)
            rep=ix.get('CA') if kind==1 else ix.get("C4'",ix.get('P')) if kind==2 else None
            if rep is None:rep=next(iter(ix.values()))
            seqid=r.label_seq if r.label_seq is not None else r.seqid.num
            prev=bool(last and kind and last.kind==kind and seqid==last.seq+1)
            u=Unit(r.name,ci,seqid,kind,code,ix,rep,prev)
            units.append(u);last=u
        seqs.extend((k,''.join(v)) for k,v in seq.items() if v)
    y=vec(coords)
    if not np.isfinite(y).all():raise ValueError("Missing position")
    return Structure(name,units,y,ids(elements),ids(owner),sorted(set(seqs)),key,[c.name for c in model])
def near_links(y,k,take,sd,rng,minimum=1.e-3):
    """Subset the short-range assay by independent priorities in each row."""
    tree=cKDTree(y);aa=[];bb=[];dd=[]
    for h in range(0,len(y),16384):
        q=y[h:h+16384]
        r,t=tree.query(q,k=min(len(y),k+1),workers=6)
        prob=rng.random(r.shape,dtype='f')
        prob[r<minimum]=-1
        g=np.argpartition(-prob,take-1,axis=1)[:,:take]
        i=np.repeat(np.arange(len(q)),take);j=g.ravel()
        mask=r[i,j]>=minimum
        aa.append(ids(h+i[mask]));bb.append(ids(t[i,j][mask]));dd.append(vec(r[i,j][mask]))
    d=np.concatenate(dd)
    d*=np.clip(1.+sd*rng.standard_normal(len(d),dtype='f'),.6,1.4)
    return edges(np.concatenate(aa),np.concatenate(bb),d)
def group_vectors(units):
    info=np.zeros((len(units),8),'f')
    for i,u in enumerate(units):
        info[i,0]=u.kind==1;info[i,1]=u.kind==2;info[i,2]=u.symbol
        info[i,3]=u.prev;info[i,4]=u.seq;info[i,5]=len(u.atoms)
        info[i,6]=u.symbol in (1,3,6,11,20,22);info[i,7]=u.symbol in (0,4,9,10,12,13,17,18,19)
    return info
def polymer(s,all_units=False):
    rng=np.random.default_rng(4113)
    units=[u for u in s.units if u.kind or all_units]
    rep=ids([u.rep for u in units]);y=vec(s.x[rep])
    n=len(units);typecode=ids([u.kind for u in units])
    links=np.asarray([u.prev for u in units],bool);links[0]=False
    j=ids(np.flatnonzero(links))
    bond=edges(j-1,j,np.where(typecode[j]==1,3.803,5.91),4.)
    bands=[];quads=[];confidence=[]
    for h in (2,3,4):
        ok=np.logical_and.reduce([links[z:n-h+z] for z in range(1,h+1)])
        i=ids(np.flatnonzero(ok));j=i+h
        d=np.maximum(.4,dist(y,i,j)+rng.normal(0,.37,len(i)))
        bands.append(edges(i,j,d,2.))
        if h==3:
            quads=ids(i[:,None]+np.arange(4))
            confidence=vec(np.where(typecode[i]==1,np.exp(-.5*((d-5.22)/.69)**2),.48*np.exp(-.5*((d-15.6)/2.4)**2)))
    near=near_links(y,80,10,.085,rng,5.4)
    a=ids(np.arange(n));b=ids((a+rng.integers(8,n-8,n))%n)
    d=dist(y,a,b)*np.clip(1.+rng.normal(0,.12,n),.6,1.4)
    wide=edges(a,b,d,.095)
    chain=ids([u.chain for u in units])
    obs=Observed('M1-Polymer',s.name,group_vectors(units),chain,bond,join(*bands,near,wide),3.8,
          meta=dict(quad=quads,confidence=confidence,types=typecode,assembly=s.assembly,sequence_count=len(s.seqs),
                    source_index=rep,names=np.asarray([u.name for u in units]),sequence=ids([u.seq for u in units]),
                    chain_labels=np.asarray(s.labels)))
    return obs,Reference(y)
def all_atom(s):
    coarse,_=polymer(s,True)
    y=s.x;idx=s.owner;n=len(y)
    bonds=[];ang=[];stereo=[];signs=[]
    for i,u in enumerate(s.units):
        pos,links=template(u.name)
        graph={}
        for a,b,d in links:
            if a in u.atoms and b in u.atoms:
                bonds.append((u.atoms[a],u.atoms[b],d))
                graph.setdefault(a,[]).append(b)
                graph.setdefault(b,[]).append(a)
        for group in graph.values():
            for j,b in enumerate(group):
                for a in group[:j]:ang.append((u.atoms[a],u.atoms[b],np.linalg.norm(pos[a]-pos[b])))
        if u.prev:
            a,b,d=('C','N',1.329) if u.kind==1 else ("O3'",'P',1.607)
            if a in s.units[i-1].atoms and b in u.atoms:bonds.append((s.units[i-1].atoms[a],u.atoms[b],d))
        names=('N','CA','C','CB') if u.kind==1 else ("C1'","C2'","C3'","O2'")
        if all(a in pos and a in u.atoms for a in names):
            vol=np.linalg.det(np.diff([pos[a] for a in names],axis=0))
            if abs(vol)>.1:
                stereo.append([u.atoms[a] for a in names]);signs.append(np.sign(vol))
    p=edges(*zip(*bonds),w=7.)
    q=edges(*zip(*ang),w=2.)
    rng=np.random.default_rng(913)
    near=near_links(y,96,9,.078,rng,2.8)
    rep=ids([u.rep for u in s.units])
    cp=join(coarse.local,coarse.far)
    long=edges(rep[cp.a],rep[cp.b],cp.d,cp.w*.17)
    info=vec(coarse.info[idx])
    info[:,4]=s.element
    info[:,5]=np.bincount(np.r_[p.a,p.b],minlength=n)
    info[:,6]=np.arange(n)==rep[idx]
    back=rep[coarse.meta['quad']]
    # Precise local stereocentres accompany the covalent main-chain terms.
    quads=np.concatenate([back,ids(stereo).reshape(-1,4)])
    confidence=np.r_[coarse.meta['confidence'],vec(signs)*.8]
    obs=Observed('M1-AllAtom',s.name,info,ids(coarse.chain[idx]),p,join(q,near,long),1.52,
          meta=dict(coarse=coarse,owner=idx,rep=rep,quad=quads,confidence=confidence,
                    atom_names=np.asarray([t for u in s.units for t in u.atoms]),
                    stereo=ids(stereo).reshape(-1,4),signs=vec(signs),assembly=s.assembly,types=s.element))
    return obs,Reference(y)
def load(name,atom=False):
    s=read(name)
    return all_atom(s) if atom else polymer(s)
