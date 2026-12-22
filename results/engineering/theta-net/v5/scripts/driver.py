# (c) 2026 Vlad-Andrei Pomirleanu
"""Subprocess isolation for separate arithmetic and memory measurements."""
from pathlib import Path
import math,sys,os,time,subprocess
import limits,custody
from seal import ROOT,QUAL,LOCK,ensure,CREDIT,write,sha,read,require_test,freeze,implementation,verify_inputs
from checks import STAGES,execute,receipt,qualification
from audit import scan
from schur import guards
DRAFT=ROOT/'.work/preflight'
RESULTS=ROOT/'results'
def record(path,**data):
    write(path,dict(data,guard=guards.receipt(),disk=limits.record()))
def process(*args):
    limits.space()
    subprocess.run([sys.executable,'-B',str(ROOT/'verify_release.py'),'--worker',*map(str,args)],check=True)
def worker(args):
    what,*params=args
    if what=='qualify':
        ensure(not LOCK.exists() and params[0] in STAGES,'Gate allowed')
        stage=params[0];result=execute(stage)
        result.update(stage=stage,implementation=implementation(),guard=guards.receipt(),disk=limits.record())
        receipt(stage,result)
        write(DRAFT/(stage+'.json'),result)
        print('Passed',stage,'combined',result['guard']['combined_peak'],flush=True)
    elif what=='prior':
        from legacy import score
        lock=require_test()
        record(RESULTS/'spot_check.json',lock=lock,**score(True))
    elif what=='regions':
        from evaluate import archived_regions
        record(RESULTS/'retained_regions.json',**archived_regions())
    elif what=='targets':
        from contract import archives
        lock=require_test()
        data=archives(True)
        before=read(QUAL.parent/'contract.json')['archives']
        ensure(data['identities']==before['identities'] and data['registry']==before['registry'],'Registry at enrollment')
        record(RESULTS/'target_inputs.json',lock=lock,**data)
    elif what=='fit':
        from train import fit
        fit(params[0])
    elif what in ('evaluate','replay','check'):
        from evaluate import evaluate
        evaluate(params[0],int(params[1]),what!='evaluate',what=='replay')
    else:raise ValueError('Worker role')
def precheck():
    if LOCK.exists():
        require_test();qualification(read(QUAL));print('Sealed qualification passed');return
    if QUAL.is_file() and read(QUAL)['implementation']==implementation():
        qualification(read(QUAL));print('Existing qualification passed');return
    DRAFT.mkdir(exist_ok=True,parents=True)
    for p in DRAFT.glob('*.json'):p.unlink()
    impl=implementation()
    guards.begin();verify_inputs()
    trees=custody.check()
    count=scan()
    for stage in STAGES:
        process('qualify',stage)
    ensure(not LOCK.exists() and impl==implementation(),'Sources remained fixed during precheck')
    record(DRAFT/QUAL.name,**{'pass':True},implementation=impl,inventory=trees['inventory'],
           files={k:sha(DRAFT/(k+'.json')) for k in STAGES},scanned=count)
    qualification(read(DRAFT/QUAL.name),DRAFT)
    if QUAL.parent.exists():QUAL.parent.rename(ROOT/'.work'/('prior-qualification-'+str(time.time_ns())))
    DRAFT.rename(QUAL.parent)
    qualification(read(QUAL))
    print('Qualification passed. Test partition remains closed.',flush=True)
def locked():
    if not LOCK.is_file():
        precheck()
        lock=freeze()
    else:lock=require_test()
    qualification(read(QUAL))
    print('Enrollment',lock,flush=True)
    if not (RESULTS/'target_inputs.json').is_file():process('targets')
    if not (RESULTS/'spot_check.json').exists():process('prior')
    if not (RESULTS/'retained_regions.json').exists():process('regions')
    from evaluate import VARIANTS,BANDS
    for name in VARIANTS:process('fit',name)
    for name in VARIANTS:
        for i in range(len(BANDS)):process('evaluate',name,i)
    from matrix import results
    info=results(False)
    if not (RESULTS/'execution.json').is_file():record(RESULTS/'execution.json',lock=lock,**info)
    print('Locked execution complete',info['predictions'],info['steps'],flush=True)
def replay():
    from matrix import results
    from evaluate import VARIANTS,BANDS,PASS,label
    lock=require_test()
    qualification(read(QUAL));results(False)
    published=(ROOT/'RELEASE.sha256').exists()
    for name in VARIANTS:
        for i in range(len(BANDS)):
            stored=(PASS/label(name)/(str(i)+'.json')).is_file()
            operation='check' if stored or published else 'replay'
            process(operation,name,i)
    info=results(True)
    post=custody.check()
    path=RESULTS/'reproduction.json'
    if not path.exists() and not published:record(path,lock=lock,after=post,**info)
    ensure(read(path)['after']==post,'Custody at replay')
    print('Replay passed',info['replayed'],'predictions,',info['det_changed'],'Det16 changes, maximum relative',
          info['max_relative'],flush=True)
def main(args):
    if args[:1]==['--worker']:return worker(args[1:])
    if args==['--precheck']:return precheck()
    if args==['--run']:return locked()
    if args==['--replay']:return replay()
    if args==['--publish']:
        from publication import publish
        return publish()
    if args==['--render']:
        from presentation.plates import render
        return render()
    raise SystemExit('Choose --precheck, --run, --replay, --render or --publish.')
