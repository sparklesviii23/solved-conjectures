# (c) 2026 Vlad-Andrei Pomirleanu
"""Static and dynamic isolation checks on the measured numerical paths."""
import ast
import re
import hashlib
from pathlib import Path
import numpy as np
from seal import ROOT,ensure,CREDIT,static,sha,digest
from registration import *
from schur.factor import Layout
from schur.runtime import array_id
from schur import guards

MODULES=('models','factor','coupling','execute','dense','stream','large','readout','observations','parity')
FORBID=('sma'+'cof','m'+'ds','eig','eigh','eigvalsh','svd','lstsq','least_squares','elastic_solve',
        'minimize','re'+'lax','partition_fold','secondary_structure','helix_template','coaxial_weld',
        'spring','empirical_bond','axis_'+'rule','radial_'+'rule','clash','preconditioner')
TABLES=('bo'+'nds.json','rib'+'bon.json','axis_'+'rule','radial_'+'rule')
def callee(node):
    if isinstance(node,ast.Attribute):return node.attr.lower()
    if isinstance(node,ast.Name):return node.id.lower()
    return ''
def inspect_tree(text,scope='operator'):
    tree=ast.parse(text);calls=0
    for node in ast.walk(tree):
        if isinstance(node,ast.Constant) and isinstance(node.value,str):
            ensure(not any(t in node.value.lower() for t in TABLES),'Side information')
        if isinstance(node,ast.ImportFrom):
            ensure(not any(s.name.lower() in FORBID for s in node.names),'Imported solver')
        if not isinstance(node,ast.Call):continue
        calls+=1
        key=callee(node.func)
        ensure(key not in FORBID and key not in ('eval','exec','__import__') or
               key=='eval' and isinstance(node.func,ast.Attribute) and ast.unparse(node.func.value)=='mx','Disallowed call')
        if scope in ('operator','schur'):
            ensure(key not in ('load','loadtxt','read_text','read_bytes','open','pickle','read','getattr','fit','predict_proba'),
                   'External lookup in learned path')
        if scope=='schur':
            ensure(key not in ('dense','dense_features','pair_block','outer','kron','meshgrid','cdist','pdist','triu_indices'),
                   'Materialized pair route')
            if key in ('empty','zeros','ones','full','reshape','allocate','broadcast_to','tile'):
                for x in node.args:
                    if isinstance(x,(ast.Tuple,ast.List)):
                        extents=[ast.unparse(y) for y in x.elts]
                        for edge in ('n','len(batch)','len(v)','len(x)','self.n'):
                            ensure(extents.count(edge)<=1,'Two graph extents')
        if scope=='operator' and key=='exact':raise ValueError('Target in model')
    return calls
def native_source(text):
    ensure(not any(re.search(r'\b'+re.escape(word)+r'\s*\(',text,re.I) for word in FORBID),'Native solver')
    ensure(not re.search(r'\b(?:n|sites|count)\s*\*\s*(?:n|sites|count)\b',text),'Quadratic storage')
    ensure(not re.search(r'\b(?:fopen|ifstream|fstream|popen|system|NSURLConnection)\b',text),'External data')
def static_checks():
    result={}
    for m in MODULES+('metrics','datasets','data'):
        path=ROOT/'src/schur'/(m+'.py');text=path.read_text()
        role='scorer' if m in ('metrics','datasets','data') else 'schur' if m in ('coupling','factor','readout') else 'operator'
        result[m]=inspect_tree(text,role)
        if m=='execute':
            methods={a.name:a for a in ast.parse(text).body if isinstance(a,ast.FunctionDef)}
            ensure('dense_features' in ast.unparse(methods['view']),'Baseline routing')
            for k in ('native_features','query','split_state'):inspect_tree(ast.unparse(methods[k]),'schur')
        if m=='models':
            for a in ast.parse(text).body:
                if isinstance(a,ast.FunctionDef) and a.name in ('point_readout','pair_readout','pair_basis','project'):
                    ensure(not any(isinstance(v,ast.Call) and callee(v.func) in
                        ('tanh','softmax','clip','sigmoid','minimum','maximum','load') for v in ast.walk(a)),'Linear projection')
    for f in ('fitting','evaluate','targets','systems'):
        result[f]=inspect_tree((ROOT/'scripts'/(f+'.py')).read_text(),'scorer')
    for p in (ROOT/'native').glob('*'):
        if p.suffix in ('.cpp','.mm','.h'):native_source(p.read_text())
    native_source((ROOT/'src/schur/coupling.metal').read_text())
    text=(ROOT/'native/factor.cpp').read_text()
    for expr in ('r(n),leaf((n+L-1)/L)','select(0,n,0,g,anchor,false)','select(h*L,end,g,b,box.pivot,true)',
                 'std::vector<Row> r','std::vector<Leaf> leaf','p2=triangle(i,p)'):
        ensure(expr in text,'Native factor path')
    ensure('for(unsigned j=0;j<2;j++)buf[j]=make(44*P*4)' in (ROOT/'native/engine.mm').read_text(),'Two buffers')
    for p in static():
        body=p.read_text()
        ensure(CREDIT in body and not re.search(forbidden(),body),'Attribution or language '+p.name)
    return dict(author=CREDIT,calls=sum(result.values()),modules=result,solvers=0,threshold=0,
                network=0,projection='linear',side_tables=0)
def validate_raw(v,source,common_id):
    ensure(v.batch.obs.fingerprint()==source and v.batch.fingerprint()==common_id,'Raw input mismatch')
    if v.name in MODES:
        f=v.chart;n=len(v);g,b,k=slots(v.name)
        ensure(f.layout.n==n and (f.layout.g,f.layout.b,f.layout.s)==(g,b,k),'Factor plan')
        ensure(f.a.shape[0] in (n,n+1) and f.a.shape==f.t.shape and f.a.shape[1]==64,'Projected rows')
        ensure(f.pivots.shape==(g+b*((n+63)//64),) and f.scratch<=480*n+8192,'Linear plan')
        ensure(all(axes.count('site')<2 and size<=1024*n+8192 for key,axes,counts,size in f.layout.allocations),
               'Two site axes or oversize array')
def validate_number(task,name,number,side):
    ensure(number==total(task) and abs(number/750000-1.)<=.005 and side==0,'Parameter or control count')
    ensure(sum(math.prod(v[0]) for v in metadata(name,task).values())==number,'Parameter registry')
def corruptions():
    labels=[]
    def reject(label,fn,*args):
        try:fn(*args)
        except (ValueError,AssertionError):labels.append(label)
        else:raise ValueError('Accepted alteration '+label)
    for task in TASKS:
        for name in families(task):
            tag=task+'/'+name+'/'
            ref=contract(task,name)
            validate_contract(ref,task,name)
            for k,x in [('updates',ref['updates']-1),('batch_size',2),('interval',125),('loss','linear'),
                        ('base',1),('dense_threshold',16),('projection','nonlinear'),('peak',.00029),
                        ('schedule','constant'),('strata',[]),('seeds',[13,29,59])]:
                reject(tag+k,validate_contract,dict(ref,**{k:x}),task,name)
            reject(tag+'uncounted',validate_number,task,name,total(task),1)
            reject(tag+'shape',validate_number,task,name,total(task)+1,0)
    for k in FORBID:
        reject('function/'+k,inspect_tree,k+'(x)')
        reject('import/'+k,inspect_tree,'from calculation import '+k)
        reject('native/'+k,native_source,'return '+k+'(x);')
    for k in TABLES:reject('path/'+k.split('.')[0],inspect_tree,repr(k))
    for k in ('empty','zeros','full','reshape','ones','tile','broadcast_to'):
        reject('allocation/'+k,inspect_tree,'np.'+k+'((n,n,4))','schur')
    for n in (16,17,25,32,63,64,65,127,509,1021,2048,4093,4096,4099,10133,1048576):
        plan=Layout(n,8,4,4,[])
        reject('site/'+str(n),plan.allocate,'x',('site','site'),(n,n),'f')
        reject('shape/'+str(n),plan.allocate,'x',('site','other'),(n,n),'f')
        reject('storage/'+str(n),plan.allocate,'x',('site','channel'),(n,8192),'f')
    ensure(len(set(labels))==len(labels) and len(labels)>=250,'Corruption labels')
    return dict(author=CREDIT,rejected=len(labels),labels=labels,unique=True)
