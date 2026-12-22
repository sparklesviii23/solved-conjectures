# (c) 2026 Vlad-Andrei Pomirleanu
"""Deterministic partitions. A reference is never an operand of the encoder."""
from dataclasses import dataclass
from functools import lru_cache
import numpy as np
from pathlib import Path
from . import data
from .runtime import array_id,fp,ix
from .observations import chain_input,points,displacement,seed_id,pair_labels
from seal import BENCH,ensure,ROOT,CREDIT,read,require_test,digest

CROPS=(512,2048,8192,32768,65536)
ORDERS=tuple(2**j for j in range(8,19))+(1048576,)
SPLIT_FILE=BENCH/'results/split.json'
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
    ensure(o.task=='N2','Task')
    if o.name.split('_')[0] not in TRAIN_SRC+VAL_SRC:require_test()
    return BENCH/'results/targets'/o.task/(o.name+'.npz')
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

def development(task,mode):
    ensure(mode in ('train','val') and task=='N2','Development only')
    for o in operator_inputs(task,mode):yield labeled(o)
def cases(task):
    ensure(task=='N2','Task')
    return [(key,n) for key in TEST_SRC for n in CROPS]+[('7K00',142090)]
def heldout(task,key,n):
    require_test()
    ensure((key,n) in cases(task),'Unregistered case')
    return labeled(atom_input(task,key,n))
def scaling(n):
    require_test()
    ensure(n in ORDERS,'Systems order')
    return labeled(atom_input('N2','scan' if n==1048576 else 'aSi',n))
