# (c) 2026 Vlad-Andrei Pomirleanu
"""Registration, integrity checks and qualification predicates."""
import ast,tokenize,math,io,re,json,os,hashlib
from pathlib import Path
import numpy as np
from theta4.training import *
from limits import ROOT,CREDIT,RAM,DISK,CACHE,FLOOR,space
from seal import canonical,listing,files,read,record,QUAL,LOCK,DIGEST
from custody import sha
LABEL=r'(?i)\b([a]i|[l]lms?|[a]gents?|[c]hatgpt|[o]penai|[c]odex|[c]laude|[p]rompts?|[a]ssistants?|[a]stra|[n]eurips)\b|/[U]sers/'
SCAN=re.compile(LABEL)
REG=ROOT/'protocol/criteria.json'
def ensure(value,msg):
    if not value:raise ValueError(msg)
def checked_strings(s):
    if SCAN.search(s):raise ValueError('Prohibited label')
def surface_check(paths):
    for p in paths:
        if p.suffix not in ('.md','.json','.jsonl','.py','.cpp','.cu','.mm','.h','.metal','.sh','.txt','.sha256'):continue
        if p.is_relative_to(ROOT/'data'):continue
        b=p.read_text()
        if p.suffix not in ('.sha256',) and p!=LOCK:ensure(CREDIT in b,'Attribution '+p.name)
        checked_strings(b)
def ncontrols(obj):
    if isinstance(obj,dict):return sum(ncontrols(v) for v in obj.values())
    if isinstance(obj,list):return sum(ncontrols(v) for v in obj)
    return int(isinstance(obj,(int,float)))
def census():
    # Conservative convention: even dimension and indexing literals are charged.
    arithmetic={}
    for p in sorted([*(ROOT/'src/theta4').glob('*'),*(ROOT/'native').glob('*')]):
        if not p.is_file():continue
        if p.suffix=='.py':
            v=sum(t.type==tokenize.NUMBER for t in tokenize.tokenize(io.BytesIO(p.read_bytes()).readline))
        elif p.suffix in ('.cu','.mm','.cpp','.h','.metal'):
            v=len(re.findall(r'(?<![A-Za-z0-9_])(?:0x[0-9a-fA-F]+|[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[epEP][-+]?[0-9]+)?',p.read_text()))
        else:continue
        arithmetic[p.name]=v
    chemical=ncontrols(read('protocol/bonds.json'))
    ribbon=ncontrols(read('protocol/chain.json'))
    total=sum(arithmetic.values())+chemical+ribbon
    return dict(author=CREDIT,literals=arithmetic,chemical=chemical,ribbon=ribbon,controls=total,trainable=NW,
                registered=NW+total,trunk=409600,head=NW-409600,
                families={name:sum(math.prod(v) for v in layouts(name).values()) for name in FAMILIES})
def registration():
    return dict(author=CREDIT,task_order=list(TASKS),families=list(FAMILIES),seeds=list(SEEDS),
       seconds={k:budget(k) for k in TASKS},scalars=[740000,765000],weights=NW,train_rows=BATCH,
       controls=census(),raw=DIGEST,minimum_free=FLOOR,max_workspace=DISK,max_cache=CACHE,max_combined=RAM,
       device_goal=2500000000,unit_minimum=2000,rejections=325,tiles=[64,1024,4096],changed_bits=0,
       steps=160,parity_strict=1.e-5,stress_restriction_tolerance=4.e-6,minimum_gradient_blocks=182,
       rank_order=32768,rank_floor=10048,rank_relative_singular_tolerance=1.e-6,
       heap_bytes=BUDGET,pair_ceiling={k:ceiling(k) for k in PAIRS},
       chiral_limits=dict(polymer=.2,atom=.2,ribbon=.2,group_hits_minimum=1,bond_strict=.012,posterior=.85),
       splits=dict(assembly=assembly.SPLIT,chromatin=dict(train=chromatin.TRAIN,validation=chromatin.VAL,test=chromatin.TEST),
         solid=dict(train=['diamond','silica'],validation=['halite'],test=['aSi'],orders=solid.ORDERS),
         surface=dict(sources=surface.NAMES,orders=surface.ORDERS),continuity=continuity.PINS),
       observations=dict(assembly='Unit topology, noisy short-range and sparse wide-range measurements',
         chromatin='Physical bins in GRCh38. Omit 180 to 1300 kb before any contact reduction.',
         loops='10 kb pixels, spans 25 through 110, top 0.1 percent within each chromosome and span',
         imaging='Mean physical distances per probe pair. Interval centroids. Intrachromosomal pairs only.',
         solid='Topological graph and perturbed positions. All reference pairs below 15 angstrom.',
         surface='Measured quotient complex, signed bending and 16 range columns with fractional deviation 0.015',
         continuity='First four observed symbols on R1. Covalent observations on R2.',
         safeguards='A dedicated Metal heap caps the pair tables. No forced system exhaustion.'),
       ablations=['leaf','jump','chirality'],cuda_execution='Unexecuted on Apple hardware')
def register():
    if LOCK.exists():raise PermissionError('Enrolled')
    record(REG,registration())
    record('protocol/scan.json',dict(reject=LABEL,attribution=CREDIT))
    print('Registered scalars',census()['registered'])
def rulebook():
    c=read(REG)
    ensure(canonical(c)==canonical(registration()),'Registration changed')
    ensure(740000<=c['controls']['registered']<=765000,'Registered capacity')
    ensure(set(c['controls']['families'].values())=={NW},'Unmatched trainable counts')
    ensure(read('protocol/scan.json')['reject']==LABEL,'Scan expression')
    return c
def source_id():
    return hashlib.sha256(listing(p for p in files() if not p.is_relative_to(QUAL.parent))).hexdigest()
def check_guard(g):
    ensure(g['author']==CREDIT and g['checks']>0 and g['denied']==0 and g['charge_usd']==0 and g['offline'] is True,'Process boundary')
    ensure(g['stop']==RAM and 0<g['rss_peak']<=g['combined_peak']<RAM and 0<=g['active_with_cache_peak']<RAM,'Resident guard')
def disk_check(d):
    ensure(d['author']==CREDIT and 0<d['workspace']<=DISK and 0<d['data']<=CACHE and d['free']>=FLOOR and d['resident']<RAM,'Disk guard')
def valid_banks(b):
    ensure(len(b)==182 and all(type(z) in (float,int) and z>0 and math.isfinite(z) for z in b),'Parameter support')
def verify_sources(src,table):
    ensure(src['author']==CREDIT and set(src['files'])==set(table),'Source set')
    for k,item in src['files'].items():
        ensure(item['author']==CREDIT and item['sha256']==table[k] and item['bytes']>0,'Acquisition fingerprint')
def check_labels(labels):
    if not len(set(labels))==len(labels):raise AssertionError('Repeated negative case')
    assert len(set(labels)) == len(labels)
    ensure(len(labels)>=325 and all(isinstance(s,str) and s.strip()==s and len(s)>0 for s in labels),'Corruption count')
def valid_fit(a,tag,name,seed):
    ensure(a['author']==CREDIT and (a['task'],a['model'],a['seed'])==(tag,name,seed),'Model identity')
    ensure(a['scalar_count']==NW and a['limit']==budget(tag),'Training specification')
    ensure(a['initial']==digest(initial(name,seed)) and re.fullmatch('[0-9a-f]{64}',a['coefficients']) and a['coefficients']!=a['initial'],'State identity')
    ensure(0<a['selected_step']<=a['steps'] and a['seen_rows']>0 and a['train_graphs']>0 and a['val_graphs']>0,'Updates')
    ensure(a['seconds']>=a['limit']-.3 and math.isfinite(a['seconds']),'Elapsed budget')
    v=a['curve']
    ensure(len(v)>=3 and min(v,key=lambda row:row[3])[0]==a['selected_step'] and min(z[3] for z in v)==a['validation'],'Validation checkpoint')
    ensure(all(len(row)==4 and min(row)>=0 and all(math.isfinite(z) for z in row) for row in v),'Training history')
    ensure(all(h[0]<j[0] and h[1]<j[1] for h,j in zip(v,v[1:])),'Update order')
    check_guard(a['guard'])
def qualify(q):
    ensure(q['author']==CREDIT and q['pass'] is True and q['data']==DIGEST and q['source']==source_id(),'Qualification identity')
    ensure(q['controls']==census(),'Capacity census')
    ensure(q['unit_count']>=2000 and q['unit_count']==len(q['units']),'Unit count')
    ensure(len(set(q['units']))==q['unit_count'],'Repeated unit')
    for code in ('metal','mlx','torch'):
        ensure(sum(v.startswith(code+'/') for v in q['units'])>=667,'Backend count')
    check_labels(q['corruptions'])
    ensure(q['steps']==160 and len(q['parity'])>=8,'Fit coverage')
    for row in q['parity']:
        ensure(0<=row['output']<1.e-5 and 0<=row['gradient']<1.e-5,'Parity threshold')
    ensure(q['tile_errors']==0 and q['inverse_errors']==0 and q['repeat_errors']==0,'Bit invariance')
    ensure(q['orientation']['orientations']==8 and q['orientation']['gradient_relative']<1.e-5,'Oriented forms')
    ensure(set(q['scramble'])==set(TASKS),'Coordinate independence roster')
    for k,v in q['scramble'].items():
        ensure(v['changed']==0 and v['independent'] and v['raw_equal'] and v['same_frame'] and v['sites']>=16,'Coordinate independence')
    ensure(q['scramble']['M4']['sites']==1048576,'Million-site witness')
    e=q['million']
    valid_banks(e['blocks'])
    ensure(e['sites']==1048576 and e['before']!=e['after'] and 0<e['step_s']<=e['inclusive_s'] and e['live_blocks']==182,'Million-site update')
    check_guard(e['combined'])
    ensure(q['rank']['sum']>10048 and len(q['rank']['blocks'])==20 and q['rank']['sites']>=32768,'Tangent dimension')
    ensure(q['rank']['sum']==sum(v['rank'] for v in q['rank']['blocks']),'Rank sum')
    for s in q['stress']:
        ensure(s['relative']<4.e-6 and s['field_change']<=s['field_bound']+1.e-4,'Restricted stress')
    ensure(q['lattice']['bit_errors']==0 and q['lattice']['max_int_error']==0,'Germ arithmetic')
    for name in PAIRS:
        a=q['heaps'][name]
        ensure(a['n']==ceiling(name) and not a['ok']['allocation_failed'] and a['next']['allocation_failed'],'Bounded heap')
    check_guard(q['guard']);disk_check(q['storage'])
    return True
