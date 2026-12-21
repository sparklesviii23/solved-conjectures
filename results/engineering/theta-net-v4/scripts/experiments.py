# (c) 2026 Vlad-Andrei Pomirleanu
"""Enrolled fits and fixed-state evaluation. Loss selection uses development splits only."""
import gc,time,sys,os,json,math,hashlib
from collections import defaultdict
from pathlib import Path
import numpy as np
import limits
from theta4.training import *
from theta4 import metrics
from checks import ensure,valid_fit,qualify,rulebook,check_guard,disk_check
from seal import ROOT,LOCK,QUAL,canonical,require_test,read,record,CREDIT
from custody import sha
FITS=ROOT/'results/fits'
TRIALS=ROOT/'results/tests'
SAMPLES=ROOT/'results/samples'
MEASURES=ROOT/'results/scaling'
ABLS=('leaf','jump','chirality')
def enrolled():
    rulebook()
    qualify(read(QUAL))
    return require_test()
def state_name(name,seed,ablation):
    return f'm{FAMILIES.index(name)}_s{seed}'+('_'+ablation if ablation else '')
def fit_key(items):
    h=hashlib.sha256()
    for e in items:
        h.update(canonical([e.state.obs.name,e.state.chart.frame.stamp(),digest(e.label),e.repeats]).encode())
    return h.hexdigest()
def load_state(tag,name,seed):
    path=folder(tag,name,seed)
    data=read(path/'fit.json')
    valid_fit(data,tag,name,seed)
    ensure(data['lock']==sha(LOCK),'Enrollment pin')
    return weights(path/'weights.npz',data['coefficients'])
def run_fit(tag):
    lock=enrolled()
    print('Training',tag,flush=True)
    train=collection(tag,'train');validation=collection(tag,'validation')
    train_id=fit_key(train);val_id=fit_key(validation)
    for name in FAMILIES:
        train_views=views(name,train);val_views=views(name,validation)
        for seed in SEEDS:
            path=folder(tag,name,seed)
            if (path/'fit.json').exists():
                load_state(tag,name,seed)
                continue
            w,stat=fit(tag,name,seed,train_views,val_views,budget(tag))
            stat.update(lock=lock,training_inputs=train_id,validation_inputs=val_id,storage=limits.record())
            valid_fit(stat,tag,name,seed)
            save_npz(path/'weights.npz',theta=w)
            record(path/'fit.json',stat)
            load_state(tag,name,seed)
            print('Fit',key(tag,name,seed),stat['steps'],stat['selected_step'],round(stat['validation'],7),round(stat['seconds'],3),flush=True)
        del train_views,val_views
        mx.clear_cache();gc.collect()
    print('Fitted',tag,flush=True)
def exact_state(tag):
    train=set();val=set();weights0={}
    for name in FAMILIES:
        for seed in SEEDS:
            d=read(folder(tag,name,seed)/'fit.json')
            train.add(d['training_inputs']);val.add(d['validation_inputs'])
            weights0[name,seed]=load_state(tag,name,seed)
    ensure(len(train)==len(val)==1 and train!=val,'Identical experiment splits')
    return weights0
def run_steps(replay=False):
    lock=enrolled();tag='M4'
    path=MEASURES/'million.json'
    if path.exists() and not replay:return
    o,r=next(development(tag,'train'));s=prepare(o)
    rows=[]
    for name in (THETA,EQUI,VECTOR,GEO):
        for seed in SEEDS:
            w=load_state(tag,name,seed)
            rec=full_step(s,r,w,False,name)
            rec.update(seed=seed,prep_s=s.stats['prep_s'],end_to_end_s=s.stats['prep_s']+rec['inclusive_s'])
            rows.append(rec)
            print('Million-site step',name,seed,round(rec['step_s'],4),rec['active'],flush=True)
            mx.clear_cache();gc.collect()
    if replay:
        orig=read(path)
        ensure(orig['lock']==lock and len(rows)==len(orig['updates']),'Scaling identity')
        for a,b in zip(rows,orig['updates']):
            for k in ('model','seed','sites','before','after','target','live_blocks','gradient'):
                ensure(a[k]==b[k],f'Supervised replay {a["model"]} {k}')
    else:record(path,dict(lock=lock,updates=rows,guard=guards.receipt(),storage=limits.record()))
def split_audit(replay=False):
    lock=enrolled()
    from Bio.Align import PairwiseAligner
    align=PairwiseAligner(mode='global',match_score=1.,mismatch_score=-1.,open_gap_score=-10.,extend_gap_score=-.5)
    split=assembly.SPLIT
    sequences={};roster={}
    for name in sum(split.values(),[]):
        s=assembly.read(name)
        sequences[name]=s.seqs
        roster[name]=dict(author=CREDIT,assembly=s.assembly,heavy_atoms=len(s.owner),sites=sum(bool(t.kind) for t in s.units),
                          chains=len(s.seqs),sequence_sha256=hashlib.sha256(canonical(s.seqs).encode()).hexdigest())
        del s
    def compare(k,l):
        peak=0.;peak30=0.;num=0;worst=None
        for kind,a in sequences[k]:
            for typ,b in sequences[l]:
                if kind!=typ:continue
                num+=1
                match=align.align(a,b)[0].counts().identities
                identity=match/max(len(a),len(b))
                if min(len(a),len(b))>=30:peak30=max(peak30,identity)
                if identity>peak:peak=identity;worst=[len(a),len(b),int(match)]
        return dict(author=CREDIT,assemblies=[k,l],compared=num,maximum=peak,maximum30=peak30,lengths_and_matches=worst)
    rows=[]
    for j,key0 in enumerate(split):
        for key1 in list(split)[j+1:]:
            for k in split[key0]:
                for l in split[key1]:rows.append(compare(k,l))
    d=dict(author=CREDIT,lock=lock,inputs=roster,pairs=rows,maximum=max(a['maximum'] for a in rows),
           maximum30=max(a['maximum30'] for a in rows),definition='Maximum global identities divided by longer chain length among like polymer types')
    path=TRIALS/'families.json'
    if replay:ensure(read(path)==d,'Sequence comparison')
    else:record(path,d)
    print('Sequence identities',d['maximum'],d['maximum30'],flush=True)
def forecasts(tag):
    for name in FAMILIES:
        for seed in SEEDS:
            yield name,seed,None
            if name==THETA:
                for a in ABLS:
                    if a=='chirality' and tag not in ('R1','M1-Polymer','M1-AllAtom'):continue
                    yield name,seed,a
def cases(tag):
    if tag=='M1-Polymer':return [('7K00',('7K00',False))]
    if tag=='M1-AllAtom':return [(v,(v,True)) for v in assembly.SPLIT['test']]
    if tag=='M2':return [('genome' if c==0 else f'chr{c}',(c,w)) for c,w in chromatin.TEST]
    if tag=='M3':return [(str(n),('aSi',n)) for n in solid.ORDERS]
    if tag=='M4':return [(str(n),('test',n)) for n in surface.ORDERS]
    if tag in ('R1','R2'):return [('continuity',())]
    raise ValueError('Case')
def acquire(tag,args):
    if tag.startswith('M1'):return assembly.load(*args)
    if tag=='M2':return chromatin.load(*args)
    if tag=='M3':return solid.load(*args)
    if tag=='M4':return surface.load(*args)
    raise ValueError("Macro case")
def coordinate_archive(tag,slug,data,replay):
    # Store every unaligned vertex. Rigid transformations used in metrics
    # and display panels never enter this archive.
    path=ROOT/'results/coordinates'/tag/(slug+'.npz')
    n=len(data['x13'])
    for j in SEEDS:
        x=data[f'x{j}']
        require(x,(n,3),np.float32)
        ensure(np.isfinite(x).all(),'Full coordinate archive')
    if not replay:save_npz(path,**data)
    info={}
    with zipfile.ZipFile(path) as a:
        ensure(a.comment==CREDIT.encode(),'Coordinate attribution')
    with np.load(path,allow_pickle=False) as a:
        ensure(set(a.files)==set(data),'Coordinate columns')
        for k,b in data.items():
            stamp=digest(b);v=a[k]
            ensure(v.dtype==b.dtype and v.shape==b.shape and digest(v)==stamp,'Coordinate payload '+k)
            info[k]=dict(author=CREDIT,shape=list(v.shape),dtype=v.dtype.str,sha256=stamp)
    return dict(author=CREDIT,file=path.relative_to(ROOT).as_posix(),sites=n,sha256=sha(path),arrays=info)
def index_columns(o):
    data=dict(chain=o.chain)
    if o.tag=='M2':
        grid=o.meta['grid']
        data.update(midpoint_bp=grid.pos,contact_support=o.meta['supported'])
    elif o.tag=='M1-Polymer':
        data.update({k:o.meta[k] for k in ('names','sequence','chain_labels','source_index')})
    elif o.tag=='M1-AllAtom':
        sub=o.meta['coarse'].meta
        data.update(owner=o.meta['owner'],element=o.meta['types'],atom=o.meta['atom_names'],
                    names=sub['names'],sequence=sub['sequence'],chain_labels=sub['chain_labels'])
    else:
        data.update(source_index=o.meta['source_index'])
        if o.tag=='M3':data.update(element=o.meta['elements'])
    return data
def uncorrected(state,ref):
    # Evaluate the common physical construction with a zero learned correction.
    x,_=correct(state,np.zeros_like(state.base))
    return dict(author=CREDIT,outputs=digest(x),metrics=metrics.score(state.obs,x,ref))
def check_archive(d):
    t=d['coordinates']
    f=ROOT/t['file']
    ensure(t['sites']>0 and sha(f)==t['sha256'],'Full coordinate identity')
    with np.load(f,allow_pickle=False) as a:
        ensure(set(a.files)==set(t['arrays']),'Coordinate register')
        for key,b in t['arrays'].items():
            v=a[key]
            ensure(v.dtype.str==b['dtype'] and list(v.shape)==b['shape'] and digest(v)==b['sha256'],'Vertex correspondence')
        for row in d['rows']:
            if row['model']!=THETA or row['ablation']:continue
            y=a['x'+str(row['seed'])]
            if 'sizes' in d:
                offsets=a['offsets']
                ensure(np.array_equal(np.diff(offsets),d['sizes']),'Continuity vertex counts')
                ids0=[digest(y[l:r]) for l,r in zip(offsets,offsets[1:])]
                h=hashlib.sha256(canonical(ids0).encode()).hexdigest()
            else:
                ensure(y.shape==(d['sites'],3),'Vertex coverage')
                h=digest(y)
            ensure(h==row['outputs'],'Full prediction checksum')
def sample(tag,slug,o,r,x,replay):
    path=SAMPLES/(tag+'_'+slug+'.npz')
    if tag=='M2':
        pairs,snap,_=chromatin.fish(o,'test')
        proxy=chromatin.probe_means(o,x,'test')
        c=2 if 2 in snap else max(snap,key=lambda k:len(snap[k][0]))
        ix,truth=snap[c]
        a=proxy[ix]
        y,_=proper(a,truth)
        step=max(1,len(x)//28000)
        keep=ids(np.random.default_rng(815).choice(len(pairs),min(len(pairs),4800),replace=False))
        data=dict(pred=x[::step],chains=o.chain[::step],aligned=y,reference=truth,probe=ix,chromosome=ids([c]),
                  fish_d=np.column_stack([pairs.d[keep],dist(proxy,pairs.a[keep],pairs.b[keep])]))
    else:
        z,_=proper(x,r.x)
        idx=ids(np.random.default_rng(815).choice(len(x),min(len(x),48000),replace=False))
        data=dict(pred=z[idx],reference=r.x[idx],chains=o.chain[idx],index=idx)
        if tag=='M4':
            data.update(normals=normals(z,o.meta['faces'])[idx],reference_normals=normals(r.x,o.meta['faces'])[idx])
    if replay:
        with np.load(path,allow_pickle=False) as archive:
            for k,a in data.items():ensure(digest(archive[k])==digest(a),'Illustration sample '+k)
    else:save_npz(path,**data)
def censored(name,seed,w,n):
    limit=ceiling(name)
    return dict(author=CREDIT,model=name,seed=seed,ablation=None,status='bounded allocation',coefficients=digest(w),
                sites=n,ceiling=limit,requested_bytes=2*(16 if name==DENSE else 8)*4*((n+7)//8*8)**2)
def isolate(data):
    """The replay identity contains deterministic outcomes, never clock readings."""
    def row(a):
        return {k:v for k,v in a.items() if k not in ('clock','storage','guard')}
    return {**{k:v for k,v in data.items() if k not in ('rows','clock','storage','guard')},'rows':[row(a) for a in data['rows']]}
def publish_case(tag,slug,d,replay):
    path=TRIALS/tag/(slug+'.json')
    if replay:
        before=isolate(read(path));after=isolate(d)
        if canonical(before)!=canonical(after):
            for a,b in zip(before['rows'],after['rows'],strict=True):
                changed=[k for k in a if canonical(a[k])!=canonical(b[k])]
                if changed:raise ArithmeticError(f'Replay discrepancy {tag} {slug} {a["model"]} {a["seed"]} {changed}')
            raise ArithmeticError('Case registration '+slug)
    else:record(path,d)
def evaluate(tag,slug,args,w,lock,replay):
    begin=time.perf_counter()
    o,r=acquire(tag,args)
    acquire_s=time.perf_counter()-begin
    print('Measured input',tag,slug,len(o),round(acquire_s,3),flush=True)
    s=prepare(o);out=[]
    geo=uncorrected(s,r)
    data=index_columns(o)
    for name,seed,abl in forecasts(tag):
        theta=w[name,seed]
        if len(o)>ceiling(name):
            out.append(censored(name,seed,theta,len(o)))
            continue
        mx.clear_cache();mx.reset_peak_memory()
        x,stat=predict(s,name,theta,abl)
        peak=int(mx.get_peak_memory())
        stat['array_peak']=peak
        stat['active_peak']=stat['device_buffers']+peak
        t=time.perf_counter()
        values=metrics.score(o,x,r)
        stat['score_s']=time.perf_counter()-t
        if name==THETA and not abl:
            data['x'+str(seed)]=x
            if seed==SEEDS[0]:sample(tag,slug,o,r,x,replay)
        fields={k:stat.pop(k) for k in ('details','outputs','raw','finite')}
        out.append(dict(author=CREDIT,status='complete',model=name,seed=seed,ablation=abl,sites=len(o),
                        coefficients=digest(theta),metrics=values,clock=stat,**fields))
        if not abl and seed==SEEDS[0]:
            print('Score',tag,slug,name,round(values.get('rmsd',values.get('rho')) or 0.,6),round(stat['wall_s'],3),flush=True)
        del x
    result=dict(author=CREDIT,task=tag,case=slug,source=o.name,sites=len(o),rows=out,lock=lock,
                observed=s.chart.frame.stamp(),clock=dict(acquisition_s=acquire_s,**s.stats),
                coordinates=coordinate_archive(tag,slug,data,replay),geometric=geo,
                guard=guards.receipt(),storage=limits.record())
    publish_case(tag,slug,result,replay)
    print('Replayed' if replay else 'Scored',tag,slug,len(out),round(time.perf_counter()-begin,3),flush=True)

def regress(tag,slug,w,lock,replay):
    start=time.perf_counter()
    entries=continuity.records(tag,'test')
    field=read('protocol/chain.json') if tag=='R1' else read('protocol/bonds.json')['table']
    build=continuity.ribbon if tag=='R1' else continuity.molecule
    groups=defaultdict(list);cases0={}
    for e in entries:
        o,r=build(e,field)
        groups[o.name].append(r)
        cases0[o.name]=o
    print('Continuity',tag,len(entries),len(groups),flush=True)
    rows=[];names=list(forecasts(tag))
    logs={model:dict(metrics=[],groups=[],hashes=[],clock=[],orientations=[]) for model in names}
    measured=hashlib.sha256()
    geometry=[];grouped=[];positions=defaultdict(list)
    for i,(label,obs) in enumerate(cases0.items()):
        s=prepare(obs)
        measured.update(canonical(s.chart.frame.stamp()).encode())
        initial_x,_=correct(s,np.zeros_like(s.base))
        geometry.extend(metrics.score(obs,initial_x,target) for target in groups[label])
        if tag=='R1':grouped.append(metrics.chain_scores(initial_x,groups[label]))
        for name,seed,ablation in names:
            d=logs[name,seed,ablation]
            x,a=predict(s,name,w[name,seed],ablation)
            d['hashes'].append(digest(x))
            if name==THETA and not ablation:positions['x'+str(seed)].append(x)
            d['clock'].append([a[k] for k in ('core_s','wall_s','end_to_end_s')])
            if tag=='R1':
                d['groups'].append(dict(source=label,count=len(groups[label]),**metrics.chain_scores(x,groups[label])))
                d['orientations'].append(a['details'])
                if i==0 and name==THETA and seed==SEEDS[0] and not ablation:
                    sample(tag,slug,obs,groups[label][0],x,replay)
            for ref in groups[label]:d['metrics'].append(metrics.score(obs,x,ref))
        if (i+1)%100==0:print('Groups',tag,i+1,flush=True)
    for name,seed,abl in names:
        d=logs[name,seed,abl]
        m={k:float(np.mean([row[k] for row in d['metrics']])) for k in ('rmsd','reflected','bond_mae')}
        if tag=='R1':
            for k in ('calls','pairs','hits','eligible'):m[k]=int(sum(v[k] for v in d['groups']))
            m['uniform']=math.fsum(v['uniform'] for v in d['groups'])
            m['excess']=m['hits']-m['uniform']
            m['f1']=2.*m['hits']/max(1,m['pairs']+m['calls'])
        dt=np.mean(np.array(d['clock']),axis=0).tolist()
        stat=dict(zip(('core_s','wall_s','end_to_end_s'),dt))
        rows.append(dict(author=CREDIT,status='complete',model=name,seed=seed,ablation=abl,
                   coefficients=digest(w[name,seed]),finite=True,metrics=m,groups=d['groups'],
                   details=d['orientations'],outputs=hashlib.sha256(canonical(d['hashes']).encode()).hexdigest(),
                   entries=d['metrics'],clock=stat))
    data={k:vec(np.vstack(v)) for k,v in positions.items()}
    data.update(offsets=ids(np.cumsum([0]+[len(v) for v in cases0.values()])),input_sha256=np.asarray(list(cases0),dtype='S64'))
    gm={k:float(np.mean([v[k] for v in geometry])) for k in ('rmsd','reflected','bond_mae')}
    if tag=='R1':
        for k in ('calls','pairs','hits','eligible'):gm[k]=int(sum(v[k] for v in grouped))
        gm['f1']=2.*gm['hits']/max(1,gm['pairs']+gm['calls'])
    result=dict(author=CREDIT,task=tag,case=slug,coordinates=coordinate_archive(tag,slug,data,replay),
                geometric=dict(author=CREDIT,metrics=gm),records=len(entries),unique_inputs=len(cases0),
                sizes=[len(v) for v in cases0.values()],rows=rows,lock=lock,
                observed=measured.hexdigest(),guard=guards.receipt(),storage=limits.record())
    publish_case(tag,slug,result,replay)
    print('Replayed' if replay else 'Scored',tag,len(rows),round(time.perf_counter()-start,3),flush=True)
def run_test(tag,replay=False):
    lock=enrolled()
    if tag.startswith('M1'):ensure(read(TRIALS/'families.json')['lock']==lock,'Split record')
    params=exact_state(tag)
    for slug,args in cases(tag):
        path=TRIALS/tag/(slug+'.json')
        if not replay and path.is_file():
            validate_case(read(path),tag,slug,lock)
            continue
        if tag in ('R1','R2'):regress(tag,slug,params,lock,replay)
        else:evaluate(tag,slug,args,params,lock,replay)
        validate_case(read(path),tag,slug,lock)
        mx.clear_cache();gc.collect()
def validate_case(d,tag,slug,lock):
    ensure(d['lock']==lock and d['task']==tag and d['case']==slug,'Case origin')
    check_guard(d['guard']);disk_check(d['storage']);check_archive(d)
    names=[(a['model'],a['seed'],a['ablation']) for a in d['rows']]
    ensure(names==list(forecasts(tag)),'Case roster')
    for a in d['rows']:
        name=a['model'];seed=a['seed']
        fit=read(folder(tag,name,seed)/'fit.json')
        ensure(a['coefficients']==fit['coefficients'],'Fixed coefficients')
        if a['status']=='bounded allocation':
            ensure(name in PAIRS and a['sites']>ceiling(name) and a['requested_bytes']>BUDGET,'Capacity censoring')
            continue
        ensure(a['status']=='complete' and a['finite'] is True and len(a['outputs'])==64,'Prediction')
        ensure(a['clock']['core_s']>0 and a['clock']['end_to_end_s']>=a['clock']['core_s'],'Elapsed time')
        m=a['metrics']
        if tag=='M2':
            ensure(m['loop_pairs']>0 and m['eligible']>0 and m['fish_pairs']>0 and m['rho'] is not None,'Independent distances')
        else:ensure(0<=m['rmsd'] and 0<=m['reflected']<=1.,'Alignment')
        if tag=='M4':ensure(m['pairs']==d['sites']*(d['sites']-1)//2 and m['drmsd']>=0.,'All pairs')
        if tag=='R1':ensure(len(a['groups'])==d['unique_inputs'] and sum(v['hits'] for v in a['groups'])==m['hits'],'Grouped calls')
        if tag in ('R1','R2'):ensure(len(a['entries'])==d['records'],'Continuity roster')
    canonical(d)
def validate_all():
    lock=enrolled();checks=0
    for tag in TASKS:
        exact_state(tag)
        for slug,args in cases(tag):
            validate_case(read(TRIALS/tag/(slug+'.json')),tag,slug,lock)
            checks+=1
    d=read(TRIALS/'families.json')
    ensure(d['lock']==lock and len(d['pairs'])==8,'Assembly family register')
    m=read(MEASURES/'million.json')
    ensure(m['lock']==lock and len(m['updates'])==12,'Measured training steps')
    ensure([(a['model'],a['seed']) for a in m['updates']]==[(k,j) for k in (THETA,EQUI,VECTOR,GEO) for j in SEEDS],'Measured step set')
    for z in m['updates']:
        check_guard(z['combined'])
        ensure(z['sites']==1048576 and z['before']!=z['after'] and z['live_blocks']==len(z['blocks']),'Observed training')
        ensure(z['before']==read(folder('M4',z['model'],z['seed'])/'fit.json')['coefficients'],'Measured state')
    return checks
