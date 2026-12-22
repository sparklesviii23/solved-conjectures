# (c) 2026 Vlad-Andrei Pomirleanu
"""Deterministic partitions. A reference is never an operand of the encoder."""
from dataclasses import dataclass
from functools import lru_cache
import numpy as np
from pathlib import Path
from . import data
from .runtime import array_id,fp,ix
from .observations import chain_input,points,displacement,seed_id,pair_labels
from seal import ensure,ROOT,CREDIT,read,require_test,digest

CROPS=(512,2048,8192,32768,65536)
ORDERS=tuple(2**j for j in range(8,19))+(1048576,)
SPLIT_FILE=ROOT/'results/split.json'
TRAIN_SRC=('1AON','1XCK','diamond','silica')
VAL_SRC=('3WU2','halite')
TEST_SRC=('7K00','4V88','aSi')
@dataclass
class Example:
    obs:object
    ref:object
    pairs:object=None
    def mark(self):
        return digest([self.obs.fingerprint(),None if self.ref is None else array_id(self.ref),
                       None if self.pairs is None else array_id(self.pairs)])

def symbols(e):return ''.join('ACGU'[a] for a in e['feats'][:,:4].argmax(1))
def sequence_check():
    require_test()
    from Bio.Align import PairwiseAligner
    align=PairwiseAligner(mode='global',match_score=1.,mismatch_score=-1.,open_gap_score=-10.,extend_gap_score=-.5)
    pools={};inventory={}
    for split,keys in data.SPLIT.items():
        pools[split]=[]
        for key in keys:
            a=data.assembly(key)
            pools[split].extend((key,k,s) for k,s in a.seqs)
            inventory[key]=dict(author=CREDIT,sequences=len(a.seqs),identity=digest(a.seqs),atoms=len(a.x),sites=sum(bool(v.kind) for v in a.units))
            del a
    @lru_cache(None)
    def identity(a,b):
        score=align.align(a,b)[0].counts().identities
        return float(score/max(len(a),len(b)))
    def sim(u,v):return identity(u[2],v[2]) if u[1]==v[1] else 0.
    # Keep the evaluation assemblies intact. Exclude a complete development
    # chain on a primary identity conflict. No structural target enters the test.
    omitted={}
    for tag,opposite in [('validation',('test',)),('train',('test','validation'))]:
        approved=[]
        for u in pools[tag]:
            if any(sim(u,v)>=.25 for other in opposite for v in pools[other]):
                omitted.setdefault(u[0],[]).append(digest([u[1],u[2]]))
            else:approved.append(u)
        pools[tag]=approved
    # Auxiliary chains are grouped before
    # applying the declared strict identity test. No distances enter this rule.
    groups=[];keep={};stats={}
    for split,key,mode,others in [('validation','R1','val',('train','test')),
                                  ('train','R1','train',('validation','test')),
                                  ('train','Scratch','train',('validation','test'))]:
        seqs=sorted({symbols(e) for e in data.records(key,mode)})
        retained=[];prior={s for _,kind,s in pools[split] if kind==2}
        for s in seqs:
            if s in prior:continue
            u=(key,2,s)
            if any(sim(u,v)>=.25 for tag in others for v in pools[tag]):continue
            pools[split].append(u);retained.append(digest(s))
        keep[key+'_'+mode]=retained
        stats[key+'_'+mode]=dict(author=CREDIT,groups=len(seqs),retained=len(retained))
    for a,b in (('train','validation'),('train','test'),('validation','test')):
        values=[(sim(u,v),u[0],v[0],len(u[2]),len(v[2])) for u in pools[a] for v in pools[b] if u[1]==v[1]]
        peak=max(values)
        groups.append(dict(author=CREDIT,splits=[a,b],maximum=peak[0],comparisons=len(values),worst=list(peak[1:])))
    return dict(author=CREDIT,assemblies=inventory,groups=groups,maximum=max(x['maximum'] for x in groups),
                auxiliary=stats,keep=keep,omitted=omitted,identity='Global identities divided by the longer length, within polymer type')

def polymer_fields(key,omitted=()):
    s=data.assembly(key)
    units=[u for u in s.units if u.kind]
    if omitted:
        import gemmi
        chains={}
        for u in units:
            symbol=gemmi.find_tabulated_residue(u.name).one_letter_code.upper()
            chains.setdefault((u.chain,u.kind),[]).append(symbol if symbol.isalpha() else 'X')
        rejected={(c,k) for (c,k),v in chains.items() if digest([k,''.join(v)]) in omitted}
        ensure(rejected,'Filtered chain')
        units=[u for u in units if (u.chain,u.kind) not in rejected]
    x=fp(s.x[ix([u.rep for u in units])])
    z=ix([u.symbol if (u.kind==1 and 0<=u.symbol<20) or (u.kind==2 and 20<=u.symbol<24) else 24 for u in units])
    c=ix([u.chain for u in units]);q=ix([u.seq for u in units])
    return z,c,q,x

def polymer(key,n,at=0,mode='linear',fields=None):
    z,c,q,x=polymer_fields(key) if fields is None else fields
    if mode=='boundary':
        boundary=1+np.flatnonzero(c[1:]!=c[:-1])
        mid=boundary[np.argmin(abs(boundary-len(z)//2))]
        at=int(np.clip(mid-n//2,0,len(z)-n))
    if mode=='chain':
        idx=np.r_[0,np.flatnonzero(c[1:]!=c[:-1])+1,len(z)]
        best=int(np.argmax(np.diff(idx)));at=int(idx[best])
    ensure(0<=at<=len(z)-n,'Polymer interval')
    interval=slice(at,at+n)
    name=key+'_'+str(n)+'_'+str(at)
    return Example(chain_input(name,z[interval],c[interval],q[interval]),fp(x[interval]))

def auxiliary(key,mode):
    chosen=set(read(SPLIT_FILE)['keep'][key+'_'+mode])
    seen=set()
    for e in data.records(key,mode):
        code=digest(symbols(e))
        if code not in chosen or code in seen:continue
        n=len(e['X']);seen.add(code)
        z=20+ix(e['feats'][:,:4].argmax(1))
        yield Example(chain_input(key+'_'+code[:14],z,np.zeros(n,'i'),np.arange(n)),fp(e['X']))
    ensure(seen==chosen,'Auxiliary group coverage')

def chains(mode):
    train=mode=='train'
    for key in (('1AON','1XCK') if train else ('3WU2',)):
        fields=polymer_fields(key,read(SPLIT_FILE)['omitted'].get(key,()))
        ensure(len(fields[0])>=512,'Development assembly')
        if train:
            at=0;i=0
            while at+128<=len(fields[0]):
                n=min((128,192,256)[i%3],len(fields[0])-at)
                yield polymer(key,n,at=at,fields=fields)
                at+=n;i+=1
        else:
            for n,at in ((128,0),(192,1152),(256,2304),(256,3456)):
                yield polymer(key,n,at=min(at,len(fields[0])-n),fields=fields)
    for key in (('R1','Scratch') if train else ('R1',)):
        yield from auxiliary(key,mode)

def subset(x,z,n,key,draw=0):
    ensure(len(x)>=n,'Physical crop')
    if len(x)==n:return fp(x),ix(z)
    anchor=seed_id(['center',key,int(draw)])%len(x)
    point=x[anchor] if draw else .5*(x.min(0)+x.max(0))
    dist=((x-point)**2).sum(1)
    # A stable secondary key preserves shells in crystallographic examples.
    take=np.argsort(dist,kind='stable')[:n]
    take.sort()
    return fp(x[take]),ix(z[take])

def physical(key):
    if key=='aSi':return data.amorphous()
    if key=='scan':return data.scan(1048576)
    if key in data.SPLIT['train']+data.SPLIT['validation']+data.SPLIT['test']:
        s=data.assembly(key)
        return s.x,s.element
    raise ValueError('Unknown coordinate source')

def atom_input(task,key,n,draw=0,raw=None):
    if key in ('diamond','silica','halite'):
        x,z=data.cell(key,n)
    else:
        if raw is None:raw=physical(key)
        x,z=subset(*raw,n,key,draw)
    return points(task,key+'_'+str(n)+'_'+str(draw),x,z)

def target_path(o):
    return ROOT/'results/targets'/o.task/(o.name+'.npz')
def labeled(o):
    path=target_path(o)
    with np.load(path,allow_pickle=False) as t:
        ensure(t['input'].item().decode()==o.fingerprint(),'Input label link')
        return Example(o,t['reference'],t['pairs'] if 'pairs' in t else None)

def operator_inputs(task,mode):
    teacher=task=='N3b';train=mode=='train'
    sources=(TRAIN_SRC if train else VAL_SRC)
    if teacher:sources=sources[:2 if train else 1]
    for key in sources:
        raw=None if key in ('diamond','silica','halite') else physical(key)
        for n in ((512,2048) if teacher else (512,1024,2048)):
            for draw in range(2 if train else 1):
                yield atom_input(task,key,n,draw,raw)
        del raw

@lru_cache(maxsize=1)
def amorphous_parts():
    require_test()
    x,z=data.amorphous()
    s=(x[:,0]-x[:,0].min())/np.ptp(x[:,0])
    cuts={'train':s<.32,'val':(s>.43)&(s<.55),'test':s>.66}
    ensure(max(np.sum(np.stack(list(cuts.values())),axis=0))==1,'Spatially disjoint crops')
    return {k:(x[keep],z[keep]) for k,keep in cuts.items()}

def qm9(e,i,mode):
    x=fp(e['X']);z=ix([1,6,7,8,9])[e['feats'][:,:5].argmax(1)]
    name='R2_'+mode+'_'+str(i)
    o,y=displacement(name,x,z,0)
    return Example(o,y)
def displaced_si(mode,n,draw):
    x,z=subset(*amorphous_parts()[mode],n,'aSi_'+mode,draw)
    name='aSi_'+mode+'_'+str(n)+'_'+str(draw)
    o,y=displacement(name,x,z,draw)
    return Example(o,y)
def development(task,mode):
    ensure(mode in ('train','val'),'Development only')
    if task=='N1':yield from chains(mode)
    elif task in ('N2','N3b'):
        for o in operator_inputs(task,mode):yield labeled(o)
    elif task=='N3a':
        entries=data.records('R2',mode)
        for i,e in enumerate(entries):
            if mode=='val' and i%10:continue
            yield qm9(e,i,mode)
        for n in (128,256,512):
            for draw in range(6 if mode=='train' else 1):
                yield displaced_si(mode,n,draw)
    else:raise ValueError('Task')

def cases(task):
    if task=='N1':
        return [(key,n) for key in TEST_SRC[:2] for n in (128,256,512,1024,2048)]+[('7K00',10133)]
    if task=='N2':return [(key,n) for key in TEST_SRC for n in CROPS]+[('7K00',142090)]
    if task=='N3a':return [('R2','all')]+[('aSi',n) for n in CROPS]
    if task=='N3b':return [(key,n) for key in TEST_SRC[:2] for n in (512,2048)]
    raise ValueError('Task')

def heldout(task,key,n):
    require_test()
    ensure((key,n) in cases(task),'Unregistered case')
    if task=='N1':
        mode='chain' if n in (128,512) else 'boundary' if n<10133 else 'linear'
        return polymer(key,n,mode=mode)
    if task=='N2':return labeled(atom_input(task,key,n))
    if task=='N3a':
        if key=='R2':
            rows=data.records('R2','test')
            ensure(n=='all' and len(rows)>0 and min(len(e['X']) for e in rows)>=16,'R2 records')
            return [qm9(e,i,'test') for i,e in enumerate(rows)]
        return displaced_si('test',n,0)
    return Example(atom_input(task,key,n),None)
def scaling(n):
    require_test()
    ensure(n in ORDERS,'Systems order')
    return labeled(atom_input('N2','scan' if n==1048576 else 'aSi',n))
