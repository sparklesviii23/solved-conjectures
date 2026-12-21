# (c) 2026 Vlad-Andrei Pomirleanu
"""A strict separation between acquisition, geometric inference and scoring."""
from dataclasses import dataclass
import time
import numpy as np
from theta4 import assembly,chromatin,solid,surface,continuity,hierarchy,chirality
from theta4.geometry import *
from theta4.families import *
from seal import read

TASKS=('M1-Polymer','M1-AllAtom','M2','M3','M4','R1','R2')
@dataclass
class State:
    obs:Observed
    base:np.ndarray
    chart:Chart
    scale:float
    stats:dict
    sheets:list|None
    def __len__(self):return len(self.obs)
def prepare(o,capture=False):
    """This entry has no reference-coordinate argument."""
    tag=o.tag
    begin=time.perf_counter();sheets=None
    if tag=='M1-Polymer':
        x,d=hierarchy.coarse_assembly(o);scale=1.6
    elif tag=='M1-AllAtom':
        x,d=hierarchy.atom_assembly(o);scale=.52
    elif tag=='M2':
        x,d=chromatin.locate(o);scale=o.unit
    elif tag=='M3':
        x,d=solid.locate(o);scale=.12
    elif tag=='M4':
        x,d=surface.locate(o)
        x=relax(x,o.local,29,.92,.004)
        scale=max(o.unit,.006*rms(x))
        d.update(vertices=o.meta['source_count'],selected=o.meta['selected_sha256'],faces=len(o.meta['faces']))
    elif tag=='R1':
        sheets=chirality.ribbon_sheets(o)
        x,d=chirality.select(o,sheets,False)
        scale=3.0
    elif tag=='R2':
        x,d=continuity.molecule_seed(o);scale=.26
    else:raise ValueError("Geometry family")
    x=centre(x)
    geometry=time.perf_counter()-begin
    v=chart(features(o,x),reciprocal(o),capture)
    stats=dict(author=CREDIT,prep_s=time.perf_counter()-begin,geometry_s=geometry,frame=v.stats,shape=d)
    return State(o,x,v,scale,stats,sheets)
def direction(o,x):
    if o.tag in ('M1-Polymer','M1-AllAtom','R1'):
        return 1 if chirality.parity(o,x)>=0 else -1
    if o.tag=='M4':return 1 if surface.handed(o,x)>=0 else -1
    return 1
def train_target(state,ref):
    o=state.obs;x=state.base
    if o.tag=='M2':
        # The supervised adjustment is measured on the chromosome 21 training
        # probes. Other training chains use only the retained contact stress.
        z=relax(x,o.far,4,.78,.28,o.unit,1.15*o.unit)
        if o.name=='chr21_1000':
            p,_,_=chromatin.fish(o,'train')
            r=relax(x,p,16,.91,.08,4*o.unit)
            use=np.unique(np.r_[p.a,p.b]);h=np.arange(use.min(),use.max()+1)
            for k in range(3):z[h,k]=x[h,k]+np.interp(h,use,r[use,k]-x[use,k])
        return vec(np.clip((z-x)/state.scale,-3.,3.))
    sign=direction(o,x)
    y,_=proper(ref.x,sign*x)
    return vec(np.clip((y*sign-x)/state.scale,-4.,4.))
def correct(state,y,dihedral=True):
    o=state.obs
    if y.shape!=state.base.shape or not np.isfinite(y).all():raise ValueError("Correction shape")
    shift=state.scale*2.*np.tanh(.5*y)
    x=centre(state.base+shift)
    info={}
    if o.tag=='R1':
        candidates=[]
        for candidate in state.sheets:
            a,_,b=np.linalg.svd(state.base.T@candidate)
            candidates.append(centre(candidate+shift@(a@b)))
        x,info=chirality.compare_ribbon(o,candidates,dihedral)
    elif o.tag.startswith('M1'):
        p=join(o.local,o.far)
        x=relax(x,p,6,.83,.15,robust=.8*o.unit)
        x=relax(x,o.local,6,.87,.02)
        x,info=chirality.select(o,[x],dihedral)
    elif o.tag=='M2':
        x=chromatin.exclude(o,relax(x,o.local,5,.9,.09,1.2*o.unit))
    elif o.tag=='M3':
        x=relax(x,o.local,5,.91,.17)
    elif o.tag=='M4':
        x=relax(x,o.local,12,.92,.008)
        x=surface.smooth(x,o.local,3)
        sign=direction(o,x);info['orientation']=sign
        x*=sign
    elif o.tag=='R2':
        x=continuity.molecule_finish(o,x)
        x,info=chirality.select(o,[x],dihedral)
    return centre(x),info
def predict(state,name,w,abl=None,view=None):
    if abl and name!=THETA:raise ValueError('Fixed-state family')
    t=time.perf_counter()
    if view is None:view=make_view(name,state)
    if abl in ('jump','leaf'):view=reduced(view,abl,state.chart)
    prep=time.perf_counter()-t
    ans=infer(name,view,w)
    x,details=correct(state,ans.y,abl!='chirality')
    wall=time.perf_counter()-t
    charged=state.stats['prep_s']-(state.chart.stats['seconds'] if name!=THETA else 0.)
    return x,dict(author=CREDIT,wall_s=wall,view_s=prep,core_s=ans.wall,device_s=ans.gpu,device_buffers=ans.active,
        geometry_s=state.stats['geometry_s'],input_s=charged,end_to_end_s=wall+charged,
        details=details,outputs=digest(x),raw=digest(ans.y),finite=bool(np.isfinite(x).all()))
def development(tag,split,full=True):
    if split not in ('train','validation'):raise ValueError("Development role")
    train=split=='train'
    if tag.startswith('M1'):
        for name in assembly.SPLIT[split]:yield assembly.load(name,tag=='M1-AllAtom')
    elif tag=='M2':
        for c,width in chromatin.TRAIN if train else chromatin.VAL:yield chromatin.load(c,width)
    elif tag=='M3':
        for name in (['diamond','silica'] if train else ['halite']):
            yield solid.load(name,32768 if train and full else 4096)
    elif tag=='M4':
        yield surface.load(split,1048576 if train and full else 32768)
    elif tag in ('R1','R2'):
        if tag=='R1':
            field=read('protocol/chain.json')
            build=lambda e:continuity.ribbon(e,field)
        else:
            table=read('protocol/bonds.json')['table']
            build=lambda e:continuity.molecule(e,table)
        for e in continuity.records(tag,'train' if train else 'val'):yield build(e)
    else:raise ValueError("Task")
