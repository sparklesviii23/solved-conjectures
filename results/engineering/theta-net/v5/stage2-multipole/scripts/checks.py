# (c) 2026 Vlad-Andrei Pomirleanu
"""Qualification gates. Every receipt is included in source enrollment."""
from pathlib import Path
import math
from seal import ROOT,QUAL,CREDIT,ensure,read,sha,implementation,write
from audit import resource
STAGES=('contract','capacity','physical','numerics','deterministic','bounds','traps')
def execute(name):
    if name=='contract':
        import contract
        return contract.verify()
    if name=='capacity':
        from schur.capacity import probe_all
        return probe_all()
    if name=='physical':
        from tests.physical import radial,sanity,symmetry
        return {**radial(),**symmetry(),**sanity()}
    if name in ('numerics','deterministic'):
        from tests.numerics import slicing,deterministic
        return slicing() if name=='numerics' else deterministic()
    if name=='bounds':
        from tests.bounds import storage
        return storage()
    if name=='traps':
        from tests.corruption import suite
        return suite()
    raise ValueError('Unregistered gate')
def receipt(name,x):
    ensure(x['stage']==name and x['implementation']==implementation(),'Unsealed implementation change')
    resource(x['guard'],x['disk'])
    if name=='contract':
        import contract
        ensure(x['inputs']==contract.MARKS and x['roots']==contract.roots() and x['exposures']==contract.MATCH,
               'Development identity')
        ensure(x['archives']['count']==53 and x['archives']['input_reconstructions']==30,'Registry identity')
        ensure(len(x['reused'])==36 and len({(r['model'],r['seed']) for r in x['reused']})==36
               and max(t['relative'] for t in x['reused'])<=5.e-6,'Reused checkpoints')
    if name=='capacity':
        from schur.capacity import maximum,HEAP
        ensure(len(x['measurements'])==12,'Allocation boundaries')
        ensure(maximum('Dense-TriMul','fp32')==4392 and maximum('Dense-TriMul','bf16')==6280,'Dense boundary')
        for r in x['measurements']:
            m=maximum(r['name'],r['dtype'])
            ensure(r['n'] in (m,m+1) and r['success']==(r['n']==m) and r['heap']==HEAP,'Heap result')
    if name=='physical':
        ensure(len(x['traces'])==24 and max(x['solve_relative'])<1.e-6,'Schur solution')
        ensure(len(x['symmetry'])==36 and len(x['far'])==len(x['active'])==2,'Regression coverage')
        for r in x['symmetry']:
            ensure(r['translation_changed']==r['permutation_changed']==0 and
                   max(r['force_relative'],r['potential_relative'],max(map(max,r['multipole_relative'])))<5.e-6,'Isometry')
        for r in x['far']:
            ensure(min(map(min,r['distances']))>35. and min(map(min,r['potential']+r['force']))>1.e-5,'Far response')
        ensure(all(a['active']==750657 for a in x['active']) and all(min(p['hop_norm'])>0. for p in x['paths']),'Activity')
        ensure(x['extensive']['lift_ratios']==[2.]*4 and max(x['extensive']['sheet_relative'])<1.e-6,'Charge scaling')
        ensure(x['trial']['steps']==1000 and x['trial']['trace'][-1]['validation']<.8*x['old']['validation'],'Sanity')
    if name=='numerics':
        ensure(len(x['sliced'])==18 and all(max(r['forward_relative'],r['gradient_relative'])<(
            5.e-7 if r['model']=='SchurOp-v2-16' else 1.e-6) and r['gradient_repeated'] for r in x['sliced']),'Tile products')
    if name=='deterministic':
        ensure(x['integer']['changed']==0 and x['integer']['unit']==2.**-30,'Exact partials')
        ensure({(r['step'],r['sites']) for r in x['cases']}=={(s,n) for s in (0,100) for n in (127,512,1031,2048,4160)},'Det16 coverage')
        for r in x['cases']:
            ensure([v['width'] for v in r['widths']]==[64,256,512,4096] and
                   len({(u['gradient'],u['output']) for u in r['widths']})==1 and
                   all(v['changed_bytes']==0 and v['gradient_relative']<5.e-7 for v in r['widths']),'Fixed widths')
            ensure({v['device'] for v in r['devices']}=={'MLX CPU','PyTorch CPU'} and
                   all(max(v['prediction_relative'],v['gradient_relative'])<5.e-6 for v in r['devices']),'CPU derivatives')
    if name=='bounds':
        ensure(x['n']==1048576 and x['observed']['matmul']>=30 and x['norm_squared']>0.
               and len(x['small'])==54 and x['bytes']<1350*1048576+32768,'Bounded execution')
    if name=='traps':
        ensure(len(x['labels'])==len(set(x['labels']))==x['rejected'] and x['rejected']>=300 and x['all_unique'],'Corruption traps')
def qualification(x,folder=QUAL.parent):
    resource(x['guard'],x['disk'])
    ensure(x['pass'] and x['implementation']==implementation() and set(x['files'])==set(STAGES),'Qualification')
    for name in STAGES:
        file=folder/(name+'.json')
        ensure(x['files'][name]==sha(file),'Qualification checksum')
        receipt(name,read(file))
    return True
