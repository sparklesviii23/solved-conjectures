# (c) 2026 Vlad-Andrei Pomirleanu
"""Run one guarded process at a time. No optimizer can read an evaluation record."""
import os
import sys
import gc
import platform
import importlib.metadata
import subprocess
from pathlib import Path
import limits
import custody
from seal import ROOT,ensure,CREDIT,write,save,read,sha,require_test,digest,canonical,QUAL,LOCK,verify_inputs,freeze
from schur import guards

WORK=ROOT/'.work'
RESULT=ROOT/'results'
def process(*args):
    limits.space()
    rss,dev=guards.charge()
    env=dict(os.environ,SCHUR_PARENT=str(int(rss)+int(dev)+25_000_000),SCHUR_METAL='1')
    command=[sys.executable,'-B',str(ROOT/'verify_release.py'),'--stage',*map(str,args)]
    print('Stage',*args,flush=True)
    subprocess.run(command,env=env,check=True)
    limits.space()

def machine():
    def readsys(key):return subprocess.check_output(['/usr/sbin/sysctl','-n',key],text=True).strip()
    libs={n:importlib.metadata.version(n) for n in ('mlx','numpy','biopython','scipy','gemmi','torch','reportlab','Pillow')}
    return dict(author=CREDIT,machine=readsys('machdep.cpu.brand_string'),cores=int(readsys('hw.ncpu')),
                bytes=int(readsys('hw.memsize')),system=platform.mac_ver()[0],python=platform.python_version(),versions=libs)
def phase(prepare_only=False):
    from checks import PARTS,PHASE,complete,qualification
    if LOCK.exists():
        print('Existing source lock',require_test(),flush=True)
        qualification(read(QUAL));verify_inputs()
        return
    verify_inputs();custody.verify()
    PHASE.mkdir(parents=True,exist_ok=True)
    for k in (*PARTS,'qualification','machine'):
        p=PHASE/(k+'.json')
        if p.exists():p.unlink()
    write(PHASE/'machine.json',machine())
    for k in PARTS:process('unit',k)
    complete()
    if not prepare_only:print('Source lock',freeze(),flush=True)
def stage(argv):
    what,*args=argv
    if what=='unit':
        from checks import unit
        unit(*args);return
    lock=require_test()
    if what=='targets':
        from targets import generate
        generate()
    elif what=='fit':
        from fitting import fit
        fit(*args)
    elif what=='match':
        from checks import matched
        x=matched(*args)
        location=RESULT/'matched'/(args[0]+'.json')
        if not location.exists():write(location,dict(x,lock=lock,guard=guards.receipt(),disk=limits.record()))
        prior=read(location)
        ensure(all(canonical(prior[k])==canonical(v) for k,v in x.items()) and prior['lock']==lock,'Match replay')
    elif what in ('case','recompute'):
        from evaluate import score
        task,key,n=args
        r=score(task,key,n if n=='all' else int(n),what=='recompute')
        if r:
            p=WORK/'recompute'/(task+'_'+key+'_'+n+'.json')
            if p.exists():p.unlink()
            write(p,dict(r,lock=lock,guard=guards.receipt(),disk=limits.record()))
    elif what=='timing':
        from systems import measure
        group,name,dt,n,repeat=args
        measure(group,name,dt,int(n),repeat=='recover')
    elif what=='finish':
        from summary import finish
        finish()
    else:raise ValueError('Stage')
    print('Process peak',guards.high_water,'bytes',flush=True)

def records():
    from schur.observations import TASKS
    from schur.datasets import cases
    for task in TASKS:
        for key,n in cases(task):yield task,key,n
def timing():
    from systems import GROUPS4,expected,path_for,plans,reset_anchor,ORDERS
    # Keep one FP32 comparison on disk for exactly one order and group.
    for group in GROUPS4:
        for n in ORDERS:
            batch=[(name,dt) for name,dt in plans(group)]
            if all(path_for(k,t,n).is_file() for k,t in batch):continue
            reset_anchor()
            for i,(name,dt) in enumerate(batch):
                present=path_for(name,dt,n).exists()
                if not present or i==0:process('timing',group,name,dt,n,'recover' if present else 'measure')
            reset_anchor()
        for n,name,dt in expected(group):
            if n not in ORDERS and not path_for(name,dt,n).exists():
                process('timing',group,name,dt,n,'measure')
    reset_anchor()

def campaign():
    from schur.observations import TASKS
    from schur.models import families
    from checks import qualification
    import fitting,evaluate
    from targets import TARGETS
    lock=require_test();qualification(read(QUAL));verify_inputs()
    if not (TARGETS/'index.json').exists():process('targets')
    # Finish the costly dense trunks first. Neither time nor accuracy can
    # affect the number of updates, the sample stream or the chosen rows.
    for task in ('N2','N3b','N1','N3a'):
        for name in families(task):
            if any(not (fitting.directory(task,name,s)/'fit.json').exists() for s in fitting.SEEDS):
                process('fit',task,name)
        process('match',task)
    for task,key,n in records():
        if not evaluate.location(task,key,n).exists():process('case',task,key,n)
    timing()
    process('finish')
    from publication import history
    print('History',history(),flush=True)
    print('Experiment complete',lock,flush=True)
def replay():
    from publication import RELEASE,REPLAY,verify,history
    from checks import qualification,receipt
    from summary import finish
    from schur.observations import TASKS
    lock=require_test();verify_inputs();qualification(read(QUAL))
    if RELEASE.exists():verify(False,False)
    summary=finish()
    for task in TASKS:process('match',task)
    reports=[]
    for task,key,n in records():
        process('recompute',task,key,n)
        t=read(WORK/'recompute'/(task+'_'+key+'_'+str(n)+'.json'))
        ensure(t['lock']==lock and t['case']==[task,key,n],'Recomputed identity');receipt(t)
        reports.append({k:t[k] for k in ('author','case','rows','changed','maximum')})
    worst=max(r['maximum'] for r in reports)
    changed=sum(r['changed'] for r in reports)
    total=sum(r['rows'] for r in reports)
    evidence=dict(author=CREDIT,lock=lock,summary=summary,maximum=worst,changed=changed,tests=total,rows=reports)
    if not REPLAY.exists():
        ensure(not RELEASE.exists(),'Existing publication');write(REPLAY,evidence)
    ensure(read(REPLAY)['summary']==summary and worst<=2.e-6,'Repeated scores')
    print('Replayed',total,'scores. Changed prediction digests',changed,'maximum difference',worst,flush=True)
    print('History',history(),flush=True)
def main(argv):
    if argv[:1]==['--stage']:return stage(argv[1:])
    if argv==['--precheck']:return phase()
    if argv==['--qualify']:return phase(True)
    if argv==['--freeze']:return print('Source lock',freeze(),flush=True)
    if argv==['--run']:return campaign()
    if argv==['--replay']:return replay()
    if argv in (['--publish'],['--verify'],[]):
        from publication import verify
        return verify(argv==['--publish'])
    raise SystemExit('Choose --precheck, --run, --replay, --publish or --verify.')
