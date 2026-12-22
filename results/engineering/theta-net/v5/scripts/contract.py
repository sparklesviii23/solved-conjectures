# (c) 2026 Vlad-Andrei Pomirleanu
"""Check source, target and fitted-state identities before opening the test partition."""
import gc,hashlib,math
from pathlib import Path
import numpy as np
import mlx.core as mx
from seal import ROOT,ORIGIN,BENCH,CREDIT,pinned,sha,read,canonical,digest,ensure,require_test
from schur.datasets import development,atom_input,TRAIN_SRC,VAL_SRC,cases,ORDERS
from schur.runtime import array_id
from fitting import SEEDS,sequence,rate,directory
STORE=BENCH/'results'
MARKS=dict(author=CREDIT,train='7d019eecc013399c94ccbd771cff7acc329e891ab0d6f06aaacaf4ed87a2fb16',
           validation='ab12fd964e0e7cb04cad597a3b6b8d0cb04b06d01c5225f3e46f8b88294e4e9d',examples=24,checks=6)
MATCH={'13':['f5a497d511990c8728ba5ebe84e183f12ce3fd6c4daca9b13c8d9448e2106486','822533e16529cf8abd4b11b5ca6fc87f61e25df37398165c1b6d3bf30cbc2e89'],
       '29':['eec2360b7c90fabcff11b602d9351d4dd4532ad0202873dc8d40337d1ae8c564','1eebe482f8e6a07991b716e018337c4ccb87c6a13904d2ba5054423ea3c6da90'],
       '53':['e9ee0701b61830d33051cf47d2c0202ced068c9acc663f659d9ee72d0aeb19ef','da2c64e590519a017db1ac8cfb4ef6f27ed0b550ac78c002b1007664b9c8594c']}
PREVIOUS=('Dense-TriMul','Pairmixer','PaiNN','GeoLinAttn','Point-FNO-3D','SchurOp-16','SchurOp-32')
DISPLAY={'SchurOp-16':'SchurOp-v1-16','SchurOp-32':'SchurOp-v1-32'}
def marks(training,validation):
    result=dict(author=CREDIT,train=digest([e.mark() for e in training]),validation=digest([e.mark() for e in validation]),
                examples=len(training),checks=len(validation))
    ensure(result==MARKS,'Input signatures')
    return result
def batches(training,seed):
    seq=sequence('N2',training,seed)
    h=hashlib.sha256(canonical(['N2',MARKS,seed,seq]).encode())
    ensure(len(seq)==4000 and digest(seq)==MATCH[str(seed)][0],'Minibatch identity')
    return seq,h
def dry_run(training,seed):
    seq,h=batches(training,seed)
    for step,(j,_) in enumerate(seq,1):
        ensure(len(training[j].obs)==(512,1024,512,2048)[(step-1)%4],'Stratum')
        h.update(np.float64(rate(step,4000)).tobytes())
    ensure([digest(seq),h.hexdigest()]==MATCH[str(seed)],'Exposure identity')
    return MATCH[str(seed)]
def expected_contract(name,precision,slots,order):
    return dict(author=CREDIT,base=0,batch_size=1,beta1=.9,beta2=.99,controls=0,decay=.01,
        dense_threshold=0,epsilon=1.e-8,floor=.05,gradient_clip=1.,interval=250,leaf_size=64 if slots else 0,
        loss='Potential mean square plus 12 times force component mean square',model=name,optimizer='AdamW',
        order=order,parameters=750657,peak=.00028,precision=precision,projection='linear',query_limit=0,
        schedule='cosine',seeds=list(SEEDS),selection='first validation minimum including zero',slots=slots,
        strata=['512','1024','512','2048'],task='N2',updates=4000,warmup=100)
def check_common(x,name,seed,lock):
    ensure((x['lock'],x['model'],x['seed'],x['task'],x['trainable'],x['steps'])==
           (lock,name,seed,'N2',750657,4000),'Matched run identity')
    ensure([x['schedule'],x['exposures']]==MATCH[str(seed)] and x['inputs']==MARKS,'Matched exposures')
    c=x['contract']
    ensure(c==expected_contract(name,x['precision'],c['slots'],c['order']),'Optimizer and parameter contract')
    if name in VARIANTS:
        ensure(c['slots']==list(sizes(name)) and c['order']=='Morton' and
               c['precision']==('bf16' if name==BF else 'fp32'),'Variant configuration')
    ensure([t['step'] for t in x['trace']]==list(range(0,4001,250)),'Validation steps')
    ensure(all(t['learning_rate']==rate(t['step'],4000) for t in x['trace'][1:]),'Update rates')
    ensure(min((t['validation'],t['step']) for t in x['trace'])==(x['validation'],x['selected_step']),'First strict minimum')
def check_identity(path,expected):
    ensure(pinned(path)==expected,'Byte identity '+path.name)
def roots():
    ensure(pinned(STORE/'code_lock/sha256_before_runs.txt')==ORIGIN,'Original source seal')
    split=STORE/'split.json';old=STORE/'matched/N2.json'
    ids=[pinned(p) for p in (split,old)]
    m=read(old)
    ensure(read(split)['lock']==m['lock']==ORIGIN and m['matched']==MATCH and m['examples']==MARKS and
           m['count']==144000 and m['task']=='N2','Original partition and exposure report')
    return ids
def archives(decode=False):
    if decode:require_test()
    index=STORE/'targets/index.json'
    summary=read(index);result={};total=0
    ensure(pinned(index)==sha(index) and summary['lock']==ORIGIN,'Registry')
    valid_names={k+'_'+str(n)+'_'+str(a) for k in TRAIN_SRC+VAL_SRC for n in (512,1024,2048)
                 for a in range(2 if k in TRAIN_SRC else 1)}
    valid_names.update(f'{k}_{n}_0' for k,n in cases('N2'))
    valid_names.update(('scan' if n==1048576 else 'aSi')+f'_{n}_0' for n in ORDERS)
    for entry in summary['files']:
        if not entry['path'].startswith('results/targets/N2/'):continue
        p=BENCH/entry['path'];check_identity(p,entry['sha256'])
        record=read(p);name=p.stem;k,n,d=name.split('_')
        ensure(name in valid_names and name not in result and name==record['name'],'Target identity')
        ensure(record['lock']==ORIGIN and record['task']=='N2' and record['summation']=='binary64'
               and record['ordered_terms']==int(n)*(int(n)-1) and record['sites']==int(n),'Direct sum')
        total+=record['ordered_terms']
        for field in ('input','archive','target','double_id'):
            ensure(len(bytes.fromhex(record[field]))==32,'Target digest')
        path=p.with_suffix('.npz')
        check_identity(path,record['archive'])
        if decode or k in TRAIN_SRC+VAL_SRC:
            o=atom_input('N2',k,int(n),int(d))
            with np.load(path,allow_pickle=False) as t:
                ensure(t['input'].item().decode()==record['input']==o.fingerprint(),'Input fingerprint')
                y=t['reference']
                ensure(set(t.files)=={'input','reference'} and y.shape==(len(o),4) and y.dtype==np.float32
                       and array_id(y)==record['target'] and np.isfinite(y).all(),'Stored reference')
        result[name]=[record[q] for q in ('input','archive','target','double_id')]
    ensure(set(result)==valid_names and len(result)==53 and total==1222260773466,'Target registry size')
    return dict(author=CREDIT,count=53,ordered_terms=total,registry=pinned(index),identities=digest(result),
                input_reconstructions=53 if decode else 30)
def fit_row(name,seed):
    d=directory('N2',name,seed)
    p=d/'fit.json';key=pinned(p);x=read(p)
    check_common(x,name,seed,ORIGIN)
    check_identity(d/'weights.npz',x['archive'])
    return dict(author=CREDIT,model=name,seed=seed,fit=key,archive=x['archive'],selected=x['selected'],
                repeat_validation=x['repeat_validation'])

from custody import V2,V2_RELEASE,previous
from fitting import checksum
from v3.geometry import sizes,VARIANTS,BF
from v3 import network
V2_LOCK='20bde1a9c37d328442efee7fb5a337c26d843e4f8e48ce413a11f336d315ae2b'
SECOND=('SchurOp-v2-16','SchurOp-v2-32','SchurOp-v2-BF16','SchurOp-v2-Det16','Global-v2-16','Random-v2-16')
REUSED=PREVIOUS+SECOND
def label(name):return DISPLAY.get(name,name)
def fit_path(name,seed):
    ensure(name in REUSED and seed in SEEDS,'Original state identity')
    return (V2 if name in SECOND else BENCH)/'results/fits/N2'/name/str(seed)
def prior(name,seed):
    p=fit_path(name,seed)
    x=read(p/'fit.json')
    check_common(x,name,seed,V2_LOCK if name in SECOND else ORIGIN)
    ensure(x['archive']==sha(p/'weights.npz'),'Reused archive')
    with np.load(p/'weights.npz',allow_pickle=False) as t:w={k:t[k] for k in t.files}
    ensure(sum(v.size for v in w.values())==750657 and all(v.dtype==np.float32 and np.isfinite(v).all() for v in w.values()),'Stored scalar count')
    ensure(checksum(w)==x['selected'],'Reused array digest')
    return x,w
def verify():
    from v3.geometry import LENGTHS,RADII
    import limits
    criteria=read(ROOT/'protocol/criteria.json')
    ensure(criteria['comparison']['seeds']==list(SEEDS) and criteria['predecessor_release']==V2_RELEASE
           and criteria['operator']['localization_support_A']==list(RADII) and criteria['operator']['pivot_lengths_A']==list(LENGTHS)
           and criteria['ceilings']['minimum_free_bytes']==limits.FLOOR and criteria['ceilings']['workspace_bytes']==limits.DISK,
           'Registered constants')
    ids=roots();registered=archives()
    manifest=previous()
    ensure(sha(V2/'results/code_lock/sha256_before_runs.txt')==V2_LOCK,'Previous enrollment')
    training=list(development('N2','train'));val=list(development('N2','val'))
    marks(training,val)
    for seed in SEEDS:dry_run(training,seed)
    states=[]
    for name in REUSED:
        for seed in SEEDS:
            if name in PREVIOUS:fit_row(name,seed)
            x,w=prior(name,seed)
            states.append(dict(author=CREDIT,model=label(name),seed=seed,archive=x['archive'],selected=x['selected'],
                               validation=x['repeat_validation'],fit=sha(fit_path(name,seed)/'fit.json')))
    specs=[]
    for name in VARIANTS:
        for seed in SEEDS:network.validate(network.initialize(seed,name))
        specs.append(expected_contract(name,'bf16' if name==BF else 'fp32',list(sizes(name)),'Morton'))
    return dict(roots=ids,reused=states,archives=registered,inputs=MARKS,exposures=MATCH,
                previous=V2_RELEASE,inventory=len(manifest),models=specs)
