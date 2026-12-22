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
from v2.geometry import allowed,shape
from v2.weights import initialize,validate
from .physical import compare_symmetry
from .bounds import extent,audit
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
    for model in PREVIOUS:
        for seed in SEEDS:
            label=f'{model} {seed} '
            path=STORE/'fits/N2'/model/str(seed)
            rec=read(path/'fit.json')
            check_common(rec,model,seed,ORIGIN)
            for key,value in [('exposures','0'*64),('schedule','1'*64),('trainable',750656),
                              ('trainable',750658),('steps',3999),('lock','2'*64),('task','other'),
                              ('seed',seed+1),('selected_step',1),('inputs',{}),('trace',rec['trace'][:-1])]:
                case(label+key+(' '+str(value) if key=='trainable' else ''),check_common,
                     dict(rec,**{key:value}),model,seed,ORIGIN)
            for key,val in [('base',1),('controls',1),('dense_threshold',16),('projection','offset model'),
                            ('epsilon',1.e-7),('beta2',.999),('decay',.02),('peak',.00029),('batch_size',2),
                            ('warmup',101),('strata',['512']),('gradient_clip',.99),('interval',500)]:
                case(label+'contract '+key,check_common,dict(rec,contract=dict(rec['contract'],**{key:val})),
                     model,seed,ORIGIN)
            for rel in ('weights.npz','fit.json'):
                p=path/rel;data=bytearray(p.read_bytes())
                data[len(data)//2]^=1
                case(label+'one changed byte '+rel,compare,hashlib.sha256(data).hexdigest(),pinned(p))
    for p in (STORE/'split.json',STORE/'matched/N2.json',STORE/'targets/index.json',STORE/'code_lock/sha256_before_runs.txt'):
        value=bytearray(p.read_bytes());value[-1]^=32
        case('source alteration '+p.name,compare,hashlib.sha256(value).hexdigest(),pinned(p))
    o=atom_input('N2','1AON',127)
    for key in ('reference','potential','force','target_coordinates','target','y','energy','teacher','double_id'):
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
    for sign in (-1,1):
        m=np.array([[0.,1.,0.],[-1.,0.,0.],[0.,0.,sign]])
        p=np.arange(40,dtype='f').reshape(-1,4)
        case('unrotated vector '+str(sign),compare_symmetry,p,p,m)
        case('reflected target '+str(sign),compare_symmetry,-p,p,m)
    w=initialize(13)
    for k in w:
        case('missing projection '+k,validate,{j:x for j,x in w.items() if j!=k})
    words=('a'+'i','l'+'lm','A'+'gent','pro'+'mpt','as'+'sistant','op'+'enai','c'+'odex','ch'+'atgpt',
           'cl'+'aude','Te'+'ichmüller','Fat'+'graph','Holo'+'graphic','Coho'+'mology','Gal'+'ois–Feistel',
           'Ne'+'urIPS','IC'+'ML','IC'+'LR','/U'+'sers/')
    for i,term in enumerate(words):case('prohibited wording '+str(i),clean,CREDIT+' '+term)
    old=read(STORE/'matched/N2.json')
    for field,value in (('combined_peak',8925000000),('offline',False),('denied',1),('charge_usd',1)):
        case('resource '+field,resource,dict(old['guard'],**{field:value}),
             dict(old['disk'],data=0,workspace=10000000))
    for field,value in (('workspace',400000001),('free',6979321855),('resident',8925000000)):
        case('disk '+field,resource,old['guard'],dict(old['disk'],**{field:value}))
    unique(labels)
    ensure(len(labels)>=300,'Negative coverage')
    return dict(rejected=len(labels),labels=labels,all_unique=True)
