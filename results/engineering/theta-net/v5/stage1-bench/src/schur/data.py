# (c) 2026 Vlad-Andrei Pomirleanu
"""Decode local observations and retain the reference separately."""
import gzip,zipfile,re,pickle,io,struct
from dataclasses import dataclass
from functools import lru_cache
import gemmi,numpy as np
from seal import source,require_test,ensure

def vec(a):return np.ascontiguousarray(a,dtype='f')
def ids(a):return np.ascontiguousarray(a,dtype='i')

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

def assembly(name):
    if name not in SPLIT['train']+SPLIT['validation']:require_test()
    if name not in sum(SPLIT.values(),[]):raise ValueError("Assembly")
    s=gemmi.read_structure(str(source(name+'.cif.gz')))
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

def cell(name,n):
    if name not in ('diamond','silica','halite'):raise ValueError('Cell')
    if name=='silica':
        with zipfile.ZipFile(source('silica.zip')) as archive:
            block=gemmi.cif.read_string(archive.read('silica_final_structures/silica_b3lyp_24oh.cif')).sole_block()
    else:block=gemmi.cif.read(str(source(name+'.cif'))).sole_block()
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
    with gzip.open(source('aSi.xyz.gz'),'rb') as f:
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

def scan(n):
    require_test()
    with gzip.open(source('manuscript.ply.gz'),'rb') as f:
        header=[]
        while len(header)<128:
            line=f.readline().decode('ascii').strip()
            if line=='end_header':break
            header.append(line)
        fmt=next(t.split()[1] for t in header if t.startswith('format '))
        if fmt not in ('binary_big_endian','binary_little_endian'):raise ValueError('Surface encoding')
        order='>' if 'big' in fmt else '<'
        def dtype(ty):
            keys={'float':'f4','double':'f8','uchar':'u1','char':'i1','uint':'u4','int':'i4','short':'i2','ushort':'u2',
                  'float32':'f4','float64':'f8','int32':'i4','uint32':'u4','uint8':'u1','int8':'i1','int16':'i2','uint16':'u2'}
            return order+keys[ty]
        nv=int(next(t for t in header if t.startswith('element vertex ')).split()[-1])
        nf=int(next(t for t in header if t.startswith('element face ')).split()[-1])
        def layout(k):
            i=next(i for i,s in enumerate(header) if s.startswith('element '+k+' '))
            items=[]
            for h in header[i+1:]:
                if h.startswith('element'):break
                if not h.startswith('property'):continue
                _,ty,desc=h.split(maxsplit=2)
                if ty=='list':
                    count,element,_=desc.split()
                    items.extend([('length',dtype(count)),('triangle',dtype(element),(3,))])
                else:items.append((desc,dtype(ty)))
            return np.dtype(items)
        from schur import guards
        guards.reserve(nv*52)
        def get(dt,n):
            v=np.empty(n,dt)
            if f.readinto(v)!=v.nbytes:raise ValueError('Truncated geometry')
            return v
        raw=get(layout('vertex'),nv)
        x=np.stack([raw[c] for c in ('x','y','z')],1).astype('f')
        del raw

    ensure(len(x)>=n and np.isfinite(x).all(),'Scan rows')
    order=np.random.default_rng(59).choice(len(x),n,replace=False)
    y=x[order]
    return vec((y-y.mean(0))*(600/np.ptp(y,axis=0).max())),np.full(n,14,'i')

_PREFIX={'R1':(18326114,18330901),'Scratch':(8407389,8462205)}
def records(task,split):
    if split=='test':require_test()
    path=source(task)

    with path.open('rb') as f:
        if split=='test':return pickle.load(f)[split]
        if task in _PREFIX:
            offset,end=_PREFIX[task]
            b=bytearray(f.read(end))
            if b[offset]!=149:raise ValueError('Linear-chain prefix')
            struct.pack_into('<Q',b,offset+1,end-offset-7)
            part=pickle.loads(b+b'u.')
        else:
            f.seek(10210706);body=f.read()
            if not body.startswith(b'\x8c\x03val'):raise ValueError("Molecular offset")
            reader=pickle._Unpickler(io.BytesIO(b'\x80\x04}('+body))
            reader.memo=dict.fromkeys(range(15532))
            reader.memo.update({4:'N',5:'feats',8:np._core.multiarray._reconstruct,11:np.ndarray,13:b'b',21:np.dtype('<f4'),
                                26:'M',33:'X',40:'chords',47:np.dtype('<i8'),51:'matching',58:np.dtype('<i8'),62:'id'})
            part=reader.load()
    if set(part)!={'train','val'}:raise ValueError("Development split")
    return part[split]
