# (c) 2026 Vlad-Andrei Pomirleanu
"""A release includes its source pin, raw archive roster, fits, measures and vector plates."""
import hashlib,os,re,subprocess,sys
from pathlib import Path
from custody import sha,verify as verify_history
from limits import ROOT,CREDIT,space
from seal import LOCK,QUAL,read,record,files,listing,data_check,require_test
from checks import ensure,surface_check,rulebook,qualify,check_guard,canonical
from theta4 import guards
from theta4.pipeline import TASKS

PUBLIC=ROOT/'RELEASE.sha256'
DOCS=('README.md','research.md','handoff.md','RESULTS_THETA_V4.md','MATHEMATICS_THETA_V4.md')
def public_files():
    for path in ROOT.rglob('*'):
        if path.is_relative_to(ROOT/'.work') or path==PUBLIC:continue
        if path.is_file():yield path
def inspect_plates():
    from plates import inspect
    p=read('results/plates.json')
    z=inspect(ROOT/'figures',p['proofs'])
    ensure(z==p['files'] and len(z)==12 and len(list((ROOT/'figures').iterdir()))==12,'Plate inventory')
    return len(z)
def verify_text():
    for item in DOCS:
        path=ROOT/item
        ensure(path.is_file() and path.stat().st_size>800,'Documentation '+item)
    surface_check(public_files())
def local_checks():
    from summary import summarize
    data_check();rulebook();require_test()
    qualify(read(QUAL))
    a=summarize(True)
    verify_text()
    n=inspect_plates()
    ensure(a['lock']==sha(LOCK),'Aggregate pin')
    check_guard(guards.receipt())
    print('Local release checks',n,'illustrations',len(a['fits']),'fits',flush=True)
def write_release():
    ensure(not PUBLIC.exists(),'Already published')
    verify_history()
    local_checks()
    data=listing(public_files());space(len(data))
    with PUBLIC.open('xb') as f:f.write(data)
    for p in [*public_files(),PUBLIC]:p.chmod(p.stat().st_mode&0o555)
    print('Published',len(data.splitlines()),'registered files',sha(PUBLIC),flush=True)
def verify_release(historical=True):
    ensure(PUBLIC.is_file(),'Missing release list')
    ensure(listing(public_files())==PUBLIC.read_bytes(),'Published inventory')
    local_checks()
    if historical:verify_history()
    print('Verified',len(PUBLIC.read_bytes().splitlines()),'files',sha(PUBLIC),flush=True)
def child(action,tag='all'):
    # Serial children release each device arena before the next task begins.
    import resource
    overhead=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    env=dict(os.environ,THETA_PARENT=str(overhead))
    subprocess.run([sys.executable,'-B',str(ROOT/'verify_release.py'),'--stage',action,tag],env=env,check=True)
def campaign(replay):
    from experiments import enrolled
    enrolled();data_check()
    if replay:verify_release(False)
    else:
        ensure(not PUBLIC.exists(),'Released work is immutable')
        for tag in TASKS:child('fit',tag)
    child('replay-step' if replay else 'step')
    child('replay-split' if replay else 'split')
    for tag in TASKS:child('replay' if replay else 'score',tag)
    from summary import summarize
    summarize(replay)
    if replay:
        verify_history()
        verify_release(False)
        print('Replay passed on the enrolled coefficients',flush=True)
    else:
        from reports import write_results
        write_results()
        child('plates')
        print('Evaluation and rendering complete',flush=True)
    check_guard(guards.receipt())
def stage(action,tag):
    from experiments import run_fit,run_steps,run_test,enrolled,split_audit
    enrolled()
    if action not in ('replay','replay-step','replay-split') and PUBLIC.exists():raise PermissionError('Immutable release')
    ensure(tag in (*TASKS,'all'),'Task')
    if action=='fit':run_fit(tag)
    elif action in ('split','replay-split'):split_audit(action=='replay-split')
    elif action in ('step','replay-step'):run_steps(action=='replay-step')
    elif action in ('score','replay'):run_test(tag,action=='replay')
    elif action=='plates':
        from plates import render
        render()
    else:raise ValueError('Schedule stage')
    check_guard(guards.receipt())
