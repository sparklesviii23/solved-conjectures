# (c) 2026 Vlad-Andrei Pomirleanu
"""Physical genome coordinates and a blind contact band on the IMR90 graph."""
import numpy as np
from pathlib import Path
import ctypes as C
from dataclasses import dataclass
from functools import lru_cache
import gzip
from scipy import sparse
from scipy.ndimage import gaussian_filter1d
from theta4.geometry import *
from theta4.hierarchy import jump,compress,cycle,restrict
from seal import require_test
import hic_index

TRAIN=((21,1000),(3,5000),(1,10000))
VAL=((4,5000),)
TEST=((2,1000),(6,5000),(8,10000),(0,3000))
def chrom_name(c):return str(c) if c!=23 else 'X'
def chrom_id(s):
    v=s.strip().lower().removeprefix('chr').upper()
    return 23 if v=='X' else int(v) if v.isdigit() else -1
@lru_cache(None)
def source():
    _,cs,frags=hic_index.header(Path('data/imr90.index').read_bytes())
    return cs,frags
@lru_cache(None)
def chains():
    spans={};lengths={}
    with gzip.open('data/GRCh37_to_GRCh38.chain.gz','rt') as f:
        for line in f:
            a=line.split()
            if not a:continue
            if a[0]=='chain':
                k=chrom_id(a[2])
                take=k in range(1,24) and a[2]==a[7] and a[4]=='+'
                if not take:continue
                t=int(a[5]);q=int(a[10]);size=int(a[8]);rev=a[9]=='-'
                lengths[k]=size
            elif take:
                h=int(a[0])
                spans.setdefault(k,[]).append((t,t+h,size-1-q if rev else q,-1 if rev else 1))
                if len(a)>1:t+=h+int(a[1]);q+=h+int(a[2])
    return lengths,{k:np.asarray(sorted(v),'int64').T for k,v in spans.items()}
def convert(k,bp):
    a,b,p,sign=chains()[1][k]
    j=np.searchsorted(a,bp,'right')-1
    ok=(j>=0)&(bp<b[j])
    return np.where(ok,p[j]+sign[j]*(bp-a[j]),-1)
def fragments(k,trans=False):
    cs,frags=source()
    if trans:
        mid=np.arange(125000,cs[k][1]+125000,250000)
        return convert(k,mid)
    end=frags[k].astype('int64')
    start=np.r_[0,end[:-1]]
    mid=(start+end)//2
    return np.r_[np.where(end-start>200000,-1,convert(k,mid)),-1]
@dataclass
class Grid:
    width:int
    chrom:np.ndarray
    pos:np.ndarray
    table:dict
    def ix(self,c,pos):
        a=self.table[c];idx=pos//self.width
        return ids(np.where((idx>=0)&(idx<len(a)),a[np.clip(idx,0,len(a)-1)],-1))
def lattice(only,width):
    keys=list(range(1,24)) if not only else [only]
    length=chains()[0]
    count={k:(length[k]+width-1)//width for k in keys}
    missing=[]
    for k in keys:
        d=fragments(k)
        covered=np.bincount(d[d>=0]//width,minlength=count[k])
        missing.append(covered==0)
    absent=np.concatenate(missing)
    include=np.ones(len(absent),bool)
    if not only:
        # Drop precisely the required excess, preferring interiors of unmapped gaps.
        from scipy.ndimage import distance_transform_edt
        take=len(include)-1000000
        if take<0 or int(absent.sum())<take:raise ValueError('Grid coverage')
        priority=distance_transform_edt(absent)
        exclude=np.argsort(-priority,kind='stable')[:take]
        if not absent[exclude].all():raise ValueError('Removed measured locus')
        include[exclude]=False
    ids_all=ids(np.cumsum(include)-1)
    ids_all[~include]=-1
    chrom=[];pos=[];table={};i=0
    for k in keys:
        t=ids_all[i:i+count[k]];table[k]=t;i+=len(t)
        bp=np.minimum(length[k]-1,np.flatnonzero(t>=0)*width+width//2)
        chrom.append(np.full(len(bp),k,'i'));pos.append(ids(bp))
    return Grid(width,np.concatenate(chrom),np.concatenate(pos),table)
def counts(grid):
    n=len(grid.pos)
    near=np.full((n,12),-1,'i');rank=np.zeros((n,12),'f');track=np.zeros((n,8),'d')
    stats=np.zeros(7,'int64')
    lib=library();lib.hic_message4.restype=C.c_char_p
    for a,b in hic_index.pairs():
        if a not in grid.table or b not in grid.table:continue
        xa=grid.ix(a,fragments(a,b!=a))
        xb=xa if a==b else grid.ix(b,fragments(b,True))
        name=f'data/imr90_{a}_{b}.blocks'.encode()
        if lib.hic4(name,a,b,n,len(xa),len(xb),*[ptr(v) for v in (xa,xb,grid.pos,near,rank,track,stats)]):
            raise ValueError(lib.hic_message4().decode())
    for k,v in grid.table.items():
        valid=v[v>=0]
        track[valid,6]=np.cumsum(track[valid,6])
    if not stats[4] or stats[1]>stats[0]*.001:raise ValueError('Fragment map '+str(stats))
    return near,rank,track,stats
def signal(grid,near,rank,track):
    # Compartment contrast is a degree-corrected power iteration of the
    # surviving long contacts. Its sign is fixed by the short-contact density.
    n=len(grid.pos);out=np.empty((n,8),'f')
    for k,v in grid.table.items():
        idx=v[v>=0]
        a=idx[0];b=idx[-1]+1
        q=track[a:b]
        sigma=max(1.,50000/grid.width)
        sm=gaussian_filter1d(np.log1p(np.maximum(0.,q[:,:7])),sigma,axis=0)
        out[a:b,:7]=sm
        base=sm[:,1]-sm[:,2];base-=np.mean(base)
        z=base.copy()
        nodes=near[a:b,6:10]-a
        weight=np.log1p(rank[a:b,6:10])*(nodes>=0)
        nodes=np.clip(nodes,0,len(idx)-1)
        for t in range(9):
            c=np.sum(weight*z[nodes],axis=1)/np.maximum(weight.sum(1),1)
            z=gaussian_filter1d(.85*c+.15*base,sigma)
            z-=z.mean();z/=max(float(z.std()),1.e-6)
        if z@base<0:z=-z
        out[a:b,7]=z
    return out
def contact_edges(grid,near,rank,track,unit):
    a,k=np.nonzero(near>=0)
    b=near[a,k];counts=rank[a,k]
    span=np.abs(grid.pos[a]-grid.pos[b]);trans=grid.chrom[a]!=grid.chrom[b]
    correction=np.maximum(1.,(track[a,0]*track[b,0])**.25)
    score=np.log1p(counts/correction*6.)
    d0=unit*np.maximum(2.,(span/grid.width)**.345)
    length=np.where(trans,1550.,np.minimum(d0,1600.)/(1.+.38*score))
    mass=np.where(trans,.007,np.where(span>1300000,.024,.165))*(.12+np.minimum(score,2.)**1.5)
    return edges(a,b,length,mass)
def load(c,width):
    if (c,width) not in TRAIN+VAL:require_test()
    if (c,width) not in TRAIN+VAL+TEST:raise ValueError('Undeclared locus grid')
    grid=lattice(c,width)
    n=len(grid.pos)
    guards.reserve(n*1200)
    near,rank,track,stats=counts(grid)
    info=signal(grid,near,rank,track)
    unit=87.*(width/1000.)**.35
    i=ids(np.flatnonzero(grid.chrom[1:]==grid.chrom[:-1]))
    span=grid.pos[i+1]-grid.pos[i]
    p=edges(i,i+1,unit*(span/width)**.34)
    far=contact_edges(grid,near,rank,track,unit)
    name=('chr'+str(c) if c else 'genome')+'_'+str(width)
    fluctuation=vec(np.column_stack([np.log1p(track[:,1])-info[:,1],np.log1p(track[:,3])-np.log1p(track[:,4])-info[:,3]+info[:,4],np.log1p(track[:,2])-info[:,2]]))
    meta=dict(grid=grid,fluctuation=fluctuation,counts=stats.tolist(),contact_support=int((track[:,0]>0).sum()),supported=(track[:,0]>0))
    return Observed('M2',name,info,grid.chrom,p,far,unit,meta=meta),Reference(None)

def macro(grid8,features,edge_a,edge_b,weight,width):
    from scipy.linalg import eigh
    from scipy.ndimage import gaussian_filter
    # Intra-domain coordinates from a metric cross at physical resolution.
    groups=ids(grid8//width)
    n=groups.max()+1
    population=np.bincount(groups,minlength=n)
    comp=np.bincount(groups,weights=features,minlength=n)/np.maximum(1,population)
    comp=np.clip(gaussian_filter1d(comp,1.3),-2.5,2.5)
    contact=np.bincount(groups[edge_a]*n+groups[edge_b],weights=weight,minlength=n*n).reshape(n,n)
    contact=gaussian_filter(contact+contact.T,.8)
    gap=np.abs(np.arange(n)[:,None]-np.arange(n))
    # Standardize contact intensity within each genomic diagonal.
    avg=np.bincount(gap.ravel(),weights=contact.ravel())/np.bincount(gap.ravel())
    signal=np.log1p(contact/(.1+avg[gap]))
    d=690.*(gap*(width/1.e6))**.31
    d*=1.+.06*np.abs(comp[:,None]-comp)
    d/=1.+.09*signal
    m=-.5*d*d
    m=m-m.mean(0)-m.mean(1)[:,None]+m.mean()
    w,Q=eigh(m,subset_by_index=(n-3,n-1),check_finite=False)
    y=Q*np.sqrt(np.maximum(w,.1))
    for j in range(3):
        if y[np.argmax(abs(y[:,j])),j]<0:y[:,j]*=-1
    y*=np.sqrt(np.trace(m)/np.square(y).sum())
    return vec(y)
def locate(obs):
    grid=obs.meta['grid'];w=grid.width
    x=np.zeros((len(obs),3),'f')
    p=obs.far
    cis=grid.chrom[p.a]==grid.chrom[p.b]
    keys=list(grid.table)
    origins=np.zeros((24,3),'f')
    if len(keys)>1:
        use=~cis
        c=grid.chrom[p.a[use]]-1;d=grid.chrom[p.b[use]]-1
        score=np.bincount(c*23+d,weights=p.w[use],minlength=23**2).reshape(23,23)
        score=score+score.T
        cm=(score+.01)**(-.25)
        np.fill_diagonal(cm,0.)
        ctr,_=distance_embedding(cm)
        origins[1:]=ctr*(2900./rms(ctr))
    row=grid.chrom[p.a]
    layout=[]
    for c,v in grid.table.items():
        valid=v[v>=0];lo=valid[0];hi=valid[-1]+1
        bp=grid.pos[lo:hi]
        k=cis&(row==c)
        y=macro(bp,obs.info[lo:hi,7],p.a[k]-lo,p.b[k]-lo,p.w[k],400000)
        layout.append(len(y))
        z=x[lo:hi]
        for j in range(3):
            z[:,j]=np.interp(bp/4.e5-.5,np.arange(len(y)),y[:,j])
        # Multiscale innovations are measured variations of the sparse map.
        s=obs.info[lo:hi]
        a=np.column_stack([s[:,3]-s[:,4],s[:,2]-s[:,1],s[:,6]-s[:,0]])
        for h in (50000,250000,1100000):
            l=h/w
            detail=gaussian_filter1d(a,max(.6,l*.16),axis=0)-gaussian_filter1d(a,l,axis=0)
            z+=np.clip(detail/np.maximum(np.std(detail,0),1.e-5),-2.5,2.5)*(64.*(h/50000)**.27)
        # A local bridge is tied to fluctuations in the three measured count bands.
        # The isotropic term supplies a finite initial volume even across gaps.
        raw=obs.meta['fluctuation'][lo:hi]
        residual=raw/np.maximum(np.std(raw,axis=0),.1)
        increment=np.random.default_rng(4332+c).standard_normal(z.shape,dtype='f')+.4*np.clip(residual,-2.,2.)
        path=np.cumsum(increment.astype('d'),axis=0)
        bridge=path-gaussian_filter1d(path,max(4.,6200./w),axis=0)
        z+=vec(bridge*(.82*obs.unit))
        z+=origins[c]
    mask=cis&(np.abs(grid.pos[p.a]-grid.pos[p.b])>1300000)
    # Compartment contacts have a bounded effect on the contour scale.
    q=edges(p.a,p.b,p.d,np.where(mask,.17*p.w,p.w))
    links=join(obs.local,q)
    x=relax(x,links,12,.94,.33,obs.unit,obs.unit)
    x=pressure(x,.9*obs.unit)
    x=relax(x,obs.local,10,.91,.08)
    return centre(x),dict(coarse_loci=int(sum(layout)),components=len(keys),measured=obs.meta['contact_support'],
         decoded=obs.meta['counts'][0],masked=obs.meta['counts'][3],retained=obs.meta['counts'][4])

def parse_trace(split):
    if split=='test':require_test()
    path='4DNFIZ4TAGXZ' if split=='test' else '4DNFI11HTWVQ'
    from scipy.spatial.distance import pdist
    from collections import defaultdict
    # Trace keys can interleave. Compact columns are sorted before distances
    # are accumulated, with duplicate probe observations averaged per trace.
    sums=defaultdict(dict);example={};intervals={};lookup={}
    info=dict(skipped=0,source=path)
    def rows():
        with gzip.open('data/'+path+'.csv.gz','rt') as f:
            factor=1000. if split=='train' else 1.
            cols=(1,2,3,4,5,6,7)
            for line in f:
                if not line.strip():continue
                if line.startswith('#'):
                    if 'xyz_unit' in line.lower():
                        unit=line.partition('=')[2].strip().lower().strip('"')
                        if unit.startswith(('micron','microm','um','µm')):factor=1000.
                        elif unit.startswith(('nm','nanom')):factor=1.
                    if 'columns' in line.lower() and '(' in line:
                        header=[k.strip(' \"').lower() for k in line.split('(',1)[1].split(')')[0].split(',')]
                        keys=['trace_id','x','y','z','chrom','chrom_start','chrom_end']
                        if all(k in header for k in keys):cols=tuple(header.index(k) for k in keys)
                    continue
                fields=line.strip().split(',') if ',' in line else line.split()
                try:
                    trace,xx,yy,zz,cc,start,end=[fields[i].strip('" ') for i in cols]
                    k=chrom_id(cc);mid=(int(start)+int(end))//2
                    x,y,z=float(xx),float(yy),float(zz)
                    if k not in range(1,24) or not math.isfinite(x+y+z):raise ValueError()
                except (ValueError,IndexError):
                    info['skipped']+=1;continue
                key=lookup.setdefault(trace,len(lookup))
                intervals[(k,mid)]=(int(start)-1,int(end))
                yield k,key,mid,x*factor,y*factor,z*factor
    import math
    raw=np.fromiter(rows(),dtype=[('k','i'),('trace','i'),('mid','i'),('x','f'),('y','f'),('z','f')])
    info.update(rows=len(raw),traces=len(lookup))
    if not len(raw):raise ValueError("No imaging coordinates")
    for c in sorted({k for k,_ in intervals}):
        rows_c=raw[raw['k']==c]
        indices,traces=np.unique(rows_c['trace'],return_inverse=True)
        pos,probe=np.unique(rows_c['mid'],return_inverse=True)
        if len(probe)==0 or len(pos)<2:continue
        if len(pos)>8192:raise ValueError("Probe lattice extent")
        trace_index=np.argsort(traces,kind='stable')
        begin=np.r_[0,np.cumsum(np.bincount(traces))]
        sums0=np.zeros((len(pos),len(pos)),'d');count=np.zeros_like(sums0)
        coords=np.column_stack([rows_c[k] for k in ('x','y','z')])
        stride=max(1,min(1024,1800000//len(pos)))
        for start in range(0,len(indices),stride):
            stop=min(start+stride,len(indices))
            ix=trace_index[begin[start]:begin[stop]]
            t=traces[ix]-start;col=probe[ix]
            data=np.zeros((stop-start,len(pos),3),'d')
            n=np.zeros(data.shape[:2],'i')
            np.add.at(data,(t,col),coords[ix]);np.add.at(n,(t,col),1)
            data/=np.maximum(1,n[:,:,None])
            for seq,z in zip(n,data):
                use=np.flatnonzero(seq)
                if len(use)<2:continue
                u=z[use]
                if c not in example or len(use)>len(example[c][0]):example[c]=(pos[use],vec(u))
                a,b=np.triu_indices(len(use),1)
                i,j=use[a],use[b]
                sums0[i,j]+=pdist(u);count[i,j]+=1
        a,b=np.nonzero(count)
        for i,j in zip(a,b):
            sums[c][(int(pos[i]),int(pos[j]))]=[float(sums0[i,j]),int(count[i,j])]
    if not sums:raise ValueError("No paired imaging probes")
    return sums,example,info,intervals
@lru_cache(maxsize=2)
def imaging(split):return parse_trace(split)
def fish(obs,split):
    sums,example,meta,_=imaging(split)
    grid=obs.meta['grid']
    rows=[];snap={}
    for c in grid.table:
        if c not in sums:continue
        pairs=np.array(list(sums[c]),'i')
        count=np.array(list(sums[c].values()),'d')
        a=grid.ix(c,pairs[:,0]);b=grid.ix(c,pairs[:,1])
        valid=(a>=0)&(b>=0)&(a!=b)
        rows.append(edges(a[valid],b[valid],(count[:,0]/count[:,1])[valid],count[valid,1]))
        pos,xyz=example[c];r=grid.ix(c,pos);good=r>=0
        snap[c]=(r[good],xyz[good])
    return join(*rows),snap,meta

@lru_cache(None)
def loop_pixels():
    require_test()
    from collections import defaultdict
    ret=defaultdict(set)
    # The published list is scored in physical 10 kb pixels after assembly conversion.
    with gzip.open('data/ImrLoops.txt.gz','rt') as f:
        for line in f:
            if not line.strip() or line.startswith('#'):continue
            u=line.split()
            try:
                c=chrom_id(u[0]);d=chrom_id(u[3])
                if c!=d or c not in range(1,24):continue
                a=(int(u[1])+int(u[2]))//2;b=(int(u[4])+int(u[5]))//2
            except (ValueError,IndexError):continue
            i,j=sorted(map(int,convert(c,np.array([a,b]))))
            if i<0:continue
            i//=10000;j//=10000
            if 25<=j-i<=110:ret[(c,j-i)].add(i)
    if not ret:raise ValueError("No loop pixels")
    return ret
def loop_score(o,x):
    grid=o.meta['grid']
    calls=hits=truth=total=0;expected=0.
    by_pixel=loop_pixels()
    for c in grid.table:
        loc=grid.ix(c,np.arange(5000,chains()[0][c],10000))
        for span in range(25,111):
            a=loc[:-span];b=loc[span:]
            ok=(a>=0)&(b>=0)
            q=np.flatnonzero(ok)
            if not len(q):continue
            target=by_pixel[(c,span)]
            gold=np.asarray([u for u in target if u<len(ok) and ok[u]],dtype='i')
            num=max(1,int(np.rint(len(q)*.001)))
            d=dist(x,a[q],b[q])
            selected=q[np.argpartition(d,num-1)[:num]]
            matches=np.intersect1d(selected,gold).size
            calls+=num;hits+=int(matches);truth+=len(gold);total+=len(q)
            expected+=num*len(gold)/len(q)
    return dict(loop_calls=calls,loop_hits=hits,loop_pairs=truth,eligible=total,
                loop_f1=2.*hits/max(1,calls+truth),expected=expected,excess=hits-expected)
def score(o,x,split):
    from scipy.stats import spearmanr,pearsonr
    p,s,meta=fish(o,split)
    result=dict(fish_pairs=len(p),probes=int(len(np.unique(np.r_[p.a,p.b]))),image_reads=int(p.w.sum()),
                imaging=meta,measured_loci=o.meta['contact_support'],records=o.meta['counts'])
    if len(p)>=3:
        proxy=probe_means(o,x,split)
        pred=dist(proxy,p.a,p.b)
        result.update(rho=float(spearmanr(p.d,pred).statistic),pearson=float(pearsonr(p.d.astype('d'),pred.astype('d')).statistic),
                      fish_mae_nm=float(np.mean(abs(pred-p.d))),fish_median_nm=float(np.median(p.d)))
    else:result.update(rho=None,pearson=None,fish_mae_nm=None,fish_median_nm=None)
    if split=='test':result.update(loop_score(o,x))
    return result

def probe_means(o,x,split):
    grid=o.meta['grid'];proxy=x.copy()
    for (c,m),(a,b) in imaging(split)[3].items():
        if c not in grid.table:continue
        row=grid.ix(c,np.asarray([m]))[0]
        if row<0:continue
        ix=grid.table[c][max(0,a//grid.width):int((b+grid.width-1)//grid.width)]
        valid=ix[ix>=0]
        if len(valid):proxy[row]=x[valid].mean(0,dtype='d')
    return proxy
def exclude(o,x,rounds=24):
    y=vec(x).copy()
    if library().exclude4(len(y),ptr(y),C.c_float(.515*o.unit),rounds):raise MemoryError("Exclusion cells")
    return y

def pressure(x,unit,repeats=1):
    """Expand crowded physical regions by the gradient of smoothed number density."""
    from scipy.ndimage import gaussian_filter,map_coordinates
    radius=.515*unit
    y=x.astype('d').copy()
    for _ in range(repeats):
        for cells in (6.,4.,3.,2.):
            side=max(radius*cells,float(np.ptp(y,axis=0).max())/164.)
            h=(y-y.min(0))/side+4
            shape=tuple(np.ceil(h.max(0)+5).astype('i'))
            key=np.ravel_multi_index(np.floor(h+.5).astype('i').T,shape)
            pop=np.bincount(key,minlength=int(np.prod(shape))).reshape(shape)
            rho=gaussian_filter(pop.astype('f'),.86,mode='constant')*((radius/side)**3)
            z=np.log(.28+rho)
            for k,component in enumerate(np.gradient(z)):
                u=map_coordinates(component,h.T,order=1,mode='nearest')
                y[:,k]-=np.clip(u,-.58,.58)*side*1.25
    return centre(vec(y))
