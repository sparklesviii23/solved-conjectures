# (c) 2026 Vlad-Andrei Pomirleanu
"""Mutations of in-memory records only. All protected files remain read-only."""
from copy import deepcopy
from dataclasses import replace
import hashlib
import numpy as np
from audit import clean,resource
from seal import ROOT,ORIGIN,CREDIT,ensure,read,sha,pinned,require_test,canonical
from contract import PREVIOUS,STORE,check_common,SEEDS
from custody import compare
from schur.datasets import atom_input
from v3.geometry import allowed,shape,sizes,VARIANTS,MAIN
from v3.network import initialize,validate
import ast,limits
from custody import BASE,TREES
from contract import SECOND,V2_LOCK,fit_path
from .bounds import extent,audit
def scientific(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node,ast.Call):
            key=ast.unparse(node.func).split('.')[-1]
            ensure(key not in ('screening','sat','log1p','orient'),'Unavailable observation or amplitude')
            if key in ('maximum','max','clip'):
                ensure(not any(isinstance(v,ast.Constant) and v.value==6/100 for v in node.args),'Unsoftened denominator')
        if isinstance(node,ast.Name):ensure(node.id!='b_u','Free constant')
def operation(x):
    ensure(np.array_equal(x,x.T) and np.all(x.diagonal()==0.),'Symmetric zero diagonal')
def congruent(a,b,c):
    ensure(np.array_equal(a,b) and np.array_equal(a,c),'Same moment action')
def unique(labels):
    ensure(len(labels)==len(set(labels)),'Duplicate label')
def suite():
    labels=[]
    def case(name,fn,*args):
        try:fn(*args)
        except (ValueError,TypeError,KeyError,PermissionError):labels.append(name)
        else:raise AssertionError('Accepted alteration '+name)
    case('duplicate negative name',unique,['n','n'])
    case('closed partition',require_test)
    for model in PREVIOUS+SECOND:
        for seed in SEEDS:
            label=f'{model} {seed} '
            path=fit_path(model,seed)
            lock=V2_LOCK if model in SECOND else ORIGIN
            rec=read(path/'fit.json')
            check_common(rec,model,seed,lock)
            for key,value in [('exposures','0'*64),('schedule','1'*64),('trainable',750656),
                              ('trainable',750658),('steps',3999),('lock','2'*64),('task','other'),
                              ('seed',seed+1),('selected_step',1),('inputs',{}),('trace',rec['trace'][:-1])]:
                case(label+key+(' '+str(value) if key=='trainable' else ''),check_common,
                     dict(rec,**{key:value}),model,seed,lock)
            for key,val in [('base',1),('controls',1),('dense_threshold',16),('projection','offset model'),
                            ('epsilon',1.e-7),('beta2',.999),('decay',.02),('peak',.00029),('batch_size',2),
                            ('warmup',101),('strata',['512']),('gradient_clip',.99),('interval',500)]:
                case(label+'contract '+key,check_common,dict(rec,contract=dict(rec['contract'],**{key:val})),
                     model,seed,ORIGIN)
            for rel in ('weights.npz','fit.json'):
                p=path/rel;data=bytearray(p.read_bytes())
                data[len(data)//2]^=1
                case(label+'one changed byte '+rel,compare,hashlib.sha256(data).hexdigest(),sha(p))
    for p in (STORE/'split.json',STORE/'matched/N2.json',STORE/'targets/index.json',STORE/'code_lock/sha256_before_runs.txt'):
        value=bytearray(p.read_bytes());value[-1]^=32
        case('source alteration '+p.name,compare,hashlib.sha256(value).hexdigest(),pinned(p))
    o=atom_input('N2','1AON',127)
    for key in ('dk','k_gradient','analytic_derivative','reference','potential','force','target_coordinates','target','y','energy','teacher','double_id'):
        fake=replace(o);object.__setattr__(fake,key,np.zeros((len(o),3),'f'))
        case('Observation extension '+key,allowed,fake)
    for field in ('q','x','k','z','index','chain'):
        case('Observation replacement '+field,allowed,replace(o,**{field:np.zeros((127,4),'f')}))
    for n in (16,63,64,127,512,1031,2048,4160,8192,65536,262144,1048576):
        case('two site labels '+str(n),shape,n,'site','site')
        case('two site dimensions '+str(n),shape,n,n,n)
        case('two site allocation '+str(n),extent,(n,n,5),n)
    with audit(127):
        case('live dense host construction',np.zeros,(127,127))
        import mlx.core as mx
        case('live dense Metal construction',mx.zeros,(127,127))
        a=mx.ones((127,5))
        case('live dense Metal product',lambda:a@a.T)
    w=initialize(13,MAIN)
    for k in w:
        case('missing projection '+k,validate,{j:x for j,x in w.items() if j!=k})
    old=read(STORE/'matched/N2.json')
    g=dict(old['guard'],limit=9000000000,stop=8925000000,combined_peak=1000000,
           rss_peak=500000,active_with_cache_peak=500000)
    d=dict(old['disk'],data=0,workspace=10000000,free=10000000000,resident=500000)
    resource(g,d)
    for field,value in (('combined_peak',8925000000),('offline',False),('denied',1),('charge_usd',1),('limit',9000000001)):
        case('resource '+field,resource,dict(g,**{field:value}),d)
    for field,value in (('workspace',350000001),('free',limits.FLOOR-1),('resident',8925000000)):
        case('disk '+field,resource,g,dict(d,**{field:value}))
    for i,term in enumerate(('a'+'i','l'+'lm','A'+'gent','pro'+'mpt','as'+'sistant','op'+'enai','c'+'odex',
                             'ch'+'atgpt','cl'+'aude','Ne'+'urIPS','IC'+'ML','IC'+'LR','/U'+'sers/')):
        case('excluded wording '+str(i),clean,CREDIT+' '+term)
    for i,key in enumerate(TREES):
        entry=read(BASE)['trees'][key]
        for op in ('modified','added','deleted'):
            fake=dict(entry)
            if op=='modified':fake['sha256']='0'*64
            else:fake['files']=entry['files']+(-1 if op=='deleted' else 1)
            case(f'protected root {i} {op}',compare,fake,entry)
    for path in (ROOT/'src/v3').glob('*.py'):
        scientific(path.read_text())
    fine=(ROOT/'src/v3/near.py').read_text()
    for power in (1,2):
        bad=fine+'\n'+'def radial(r):return 1. / mx.maximum(r, '+str(6/100)+')**'+str(power)
        case('singular filter '+str(power),scientific,bad)
    case('forbidden observed derivative',scientific,fine+'\ndef slope(x):return screening(x)[1]')
    case('hidden global counts',scientific,fine+'\ndef mass(v):return mx.log1p(v)')
    case('bias channel',scientific,fine+'\nb_u=1')
    action=np.eye(4);moments=[action.copy() for _ in range(3)]
    congruent(*moments)
    for i in range(3):
        q=deepcopy(moments)
        q[i]+=.02*(action@action)
        case('unmatched squared dual moment '+str(i),congruent,*q)
    case('unilateral directed mask',operation,np.array([[0.,1.],[0.,0.]]))
    case('self term',operation,np.eye(2))
    case('misordered signs',operation,np.array([[0.,-1.],[1.,0.]]))
    for model in VARIANTS:
        for i in range(3):
            a=list(sizes(model));a[i]+=1
            case('altered tier '+model+' '+str(i),compare,tuple(a),sizes(model))
    unique(labels)
    ensure(len(labels)>=400,'Negative coverage')
    return dict(rejected=len(labels),labels=labels,all_unique=True)
