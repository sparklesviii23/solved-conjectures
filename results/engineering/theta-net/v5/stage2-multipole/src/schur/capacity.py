# (c) 2026 Vlad-Andrei Pomirleanu
"""Explicit allocation policy. Never force process-wide memory exhaustion."""
from functools import lru_cache
import numpy as np
from .runtime import lib,ptr
from .models import DENSE,MIX,FNO,VECTOR,ATTN,STANDARD,S16,FAST,S32
from . import guards
from seal import ensure,CREDIT

HEAP=8_000_000_000//16384*16384
def tables(name,fit=False):
    ensure(name in (DENSE,MIX),'Pair storage')
    return 8 if fit else 3 if name==DENSE else 2
def rounded(n):return (n+7)//8*8
def storage(name,n,precision,fit=False):
    row=rounded(n);b=4 if precision=='fp32' else 2
    table=row*row*32*b;slab=row*128*32*8*b
    page=lambda count:(count+16383)//16384*16384
    return page(table)*tables(name,fit)+page(slab)
@lru_cache(None)
def maximum(name,precision,fit=False):
    i=16
    while storage(name,i+8,precision,fit)<=HEAP:i+=8
    return i
def probe(name,n,precision):
    m=lib();guards.reserve(HEAP)
    stats=np.empty(6,'uint64')
    ret=m.reserve_pair(n,tables(name),4 if precision=='fp32' else 2,ptr(stats))
    ensure(ret in (0,1) and stats[0]==HEAP,'Heap request')
    return dict(author=CREDIT,name=name,n=n,dtype=precision,success=ret==0,
                heap=int(stats[0]),table=int(stats[1]),slab=int(stats[2]),allocated=int(stats[3]),
                used=int(stats[4]),max_buffer=int(stats[5]))
def probe_all():
    a=[]
    for name in (DENSE,MIX):
        for dt in ('fp32','fp16','bf16'):
            end=maximum(name,dt)
            pair=[probe(name,n,dt) for n in (end,end+1)]
            ensure([u['success'] for u in pair]==[True,False],'Physical heap extent')
            a.extend(pair)
    return dict(author=CREDIT,measurements=a,guard=guards.receipt())
