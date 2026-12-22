# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify every qualification record before the read-only source enrollment."""
from seal import ROOT,QUAL,CREDIT,ensure,read,sha,implementation,write
from audit import resource
STAGES=('contract','traps','algebra','numerics','symmetry','deterministic','physical','small',
        'million_16','million_32','million_det','legacy')
def execute(name):
    if name=='contract':
        import contract
        return contract.verify()
    if name=='legacy':
        from legacy import score
        return score(False)
    if name=='algebra':
        from tests.algebra import suite
        return suite()
    if name in ('physical','symmetry'):
        from tests.physical import stability,symmetry
        return stability() if name=='physical' else symmetry()
    if name in ('numerics','deterministic'):
        from tests.numerics import slicing,deterministic
        return slicing() if name=='numerics' else deterministic()
    if name=='small' or name.startswith('million_'):
        from tests.bounds import small,million,WIDE,DET,MAIN
        if name=='small':return small()
        return million({'million_32':WIDE,'million_16':MAIN,'million_det':DET}[name])
    if name=='traps':
        from tests.corruption import suite
        return suite()
    raise ValueError('Unregistered gate')
def receipt(name,x):
    ensure(name in STAGES and x['stage']==name and x['implementation']==implementation(),'Qualification source')
    resource(x['guard'],x['disk'])
    if name=='contract':
        import contract
        ensure(x['inputs']==contract.MARKS and x['roots']==contract.roots() and x['exposures']==contract.MATCH,
               'Development identity')
        ensure(x['archives']['count']==53 and x['archives']['input_reconstructions']==30,'Registry identity')
        ensure(len(x['reused'])==39 and len({(r['model'],r['seed']) for r in x['reused']})==39
               and x['inventory']==487 and x['previous']==contract.V2_RELEASE,'Reused checkpoints')
        ensure(len(x['models'])==6 and all(q['parameters']==750657 and q['base']==q['controls']==q['dense_threshold']==0
               for q in x['models']),'Parameter counts')
    if name=='legacy':
        ensure([v['model'] for v in x['records']]==['Dense-TriMul','PaiNN','SchurOp-v2-32']
               and all(v['validation']==v['expected'] and len(v['individual'])==6 for v in x['records']),'Prior scores')
    if name=='algebra':
        ensure(x['regularity']['maximum']<=4. and len(x['newton'])==6 and x['adjugate']<2.e-6
               and all(max(v[1:])<2.e-6 for v in x['newton']),'Local limits and inverse')
        ensure(len(x['activity'])==6 and all(v['active']==750657 and v['zero_model']==0 for v in x['activity']),'Live counts')
        ensure(len(x['impulses'])==4 and all(max(v['linear'],v['scale'],v['symmetry'])<1.e-6
               and max(p['error'] for p in v['impulse'])<2.e-6 for v in x['impulses']),'Discrete action')
    if name=='physical':
        z=x['spacing']
        ensure(z['minimum']>=.04 and z['maximum']<.35 and z['edges_below']>.95 and x['diameter_lower_bound']>140.,
               'Witness scales')
        ensure([v['step'] for v in x['checks']]==[0,250] and x['trial']['steps']==250,'Short fit')
        for q in x['checks']:
            ensure(q['surface']['force_relative']<.85 and q['mean']<=.05 and len(q['probes'])==3,'Surface and probes')
            if q['step']==250:ensure(max(q['crystal']['potential'],q['crystal']['force_relative'])<.4,'Crystal scores')
            u=q['origin']
            ensure(u['sites']==32768 and u['shift']==[1200.,-2400.,3600.] and
                   max(u['rebased']+u['outputs']+[v['maximum'] for v in u['absolute']])<5.e-6,'Moment origins')
            ensure(all(q['reassembly']<2.e-6 and len(q['parts'])==3 for q in q['channels']),'Component decomposition')
    if name=='symmetry':
        tests=[v for r in x['cases'] for v in r['trials']]
        ensure(len(tests)==216 and len({r['model'] for r in x['cases']})==6 and sum(v['reflection'] for v in tests)==108 and
               all(v['translation_bytes']==v['permutation_bytes']==0 and
                   max(v['potential'],v['force'],v['screening_gradient'])<5.e-6 for v in tests),'Rigid motions')
    if name=='numerics':
        ensure(len(x['cases'])==20 and all(max(v['gradient_relative'],v['compiled_relative'])<5.e-7 and v['repeat_changed']==0
               for v in x['cases']),'Mixed derivative agreement')
    if name=='deterministic':
        ensure(x['integer']['changed']==0 and x['integer']['unit']==2.**-30,'Exact partials')
        ensure({(r['step'],r['source'],r['sites']) for r in x['cases']}==
          {(s,k,n) for s in (0,100) for k,ns in [('1AON',(127,512,1031,2048,4160)),('3WU2',(512,2048))] for n in ns},
          'Det16 coverage')
        for r in x['cases']:
            ensure([v['width'] for v in r['widths']]==[64,256,512,4096] and r['one_slab_relative']<1.e-6 and
                   len({u['output'] for u in r['widths']})==1 and
                   all(v['changed_bytes']==0 and max(v['gradient_relative'],v['prediction_relative'])<1.e-6 for v in r['widths']),'Fixed widths')
            ensure(r['device']['device']=='PyTorch CPU binary64' and
                   max(v for k,v in r['device'].items() if k.endswith('_relative'))<5.e-6,'CPU derivatives')
    if name=='small':
        ensure(len(x['small'])==54 and x['static']['products']>20,'Small orders')
    if name.startswith('million_'):
        ensure(x['n']==1048576 and x['observed']['matmul']>=30 and x['norm_squared']>0.
               and x['active']<750000000 and x['combined']<8000000000 and x['initial']!=x['updated']
               and x['bytes']<1350*1048576+65536,'Bounded execution')
    if name=='traps':
        ensure(len(x['labels'])==len(set(x['labels']))==x['rejected'] and x['rejected']>=400 and x['all_unique'],'Corruption traps')
def qualification(x,folder=QUAL.parent):
    resource(x['guard'],x['disk'])
    ensure(x['pass'] and x['implementation']==implementation() and set(x['files'])==set(STAGES),'Qualification')
    for name in STAGES:
        file=folder/(name+'.json')
        ensure(x['files'][name]==sha(file),'Qualification checksum')
        receipt(name,read(file))
    return True
