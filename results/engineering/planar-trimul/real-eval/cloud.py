"""© 2026 Vlad-Andrei Pomirleanu. Single-use evaluation jobs."""
import datetime as dt
import fcntl
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
import time
from decimal import Decimal
from pathlib import Path
import modal
from worker_entry import execute_once

root = Path('../nucleo-math-fixes/upstream_nucleo')
rev = 'c48a9cb3f3f8977841b53160efa7352deb462c3e'
weight = '88a1d8ff7ba7e40632434067745e6cd0446fb154c6deaeb09895a99870d57d51'
ledger = Path('results/modal_ledger.json')
image = 'im-g6gTxQYkWF6DbO6Z2HiWEk'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bundle(script):
    files = {'10ZT.json':Path('results/10ZT.json'), 'pairs.json':Path('results/pairs.json'),
             script:Path(script)}
    if script.startswith('experiments/'):
        files['panel.json']=Path('results/panel.json')
    for directory in ('nucleo','runner','configs'):
        for p in (root/directory).rglob('*'):
            if p.is_file() and p.suffix not in ('.pyc','.so'):
                files[str(p.relative_to(root))] = p
    for p in Path('src').glob('*.py'):
        files[str(p)] = p
    for name in ('__init__','admissibility','fast_jl','h2_trimul','planar_layout','triton_kernels'):
        path = Path('planar_trimul', name+'.py')
        files[str(path)] = Path('..') / path
    buf = io.BytesIO()
    hashes = {}
    with tarfile.open(fileobj=buf,mode='w:gz') as tar:
        for name,path in files.items():
            data = path.read_bytes()
            hashes[name] = sha(data)
            item = tarfile.TarInfo(name)
            item.size = len(data)
            tar.addfile(item,io.BytesIO(data))
    return buf.getvalue(),hashes


def save():
    tmp = ledger.with_suffix('.tmp')
    tmp.write_text(json.dumps(state,indent=2))
    tmp.replace(ledger)


def idle():
    for _ in range(45):
        raw = subprocess.check_output([sys.executable,'-m','modal','container','list','--json'],text=True,timeout=30)
        count = len(json.loads(re.sub(r'\x1b\[[0-9;]*m','',raw)))
        state['containers'] = count
        state['checked_utc'] = dt.datetime.now(dt.timezone.utc).isoformat()
        save()
        if count == 0:
            return
        time.sleep(2)
    raise RuntimeError('Workspace busy')


def reconcile():
    start = dt.datetime.fromisoformat(jobs[0]['time']).replace(minute=0,second=0,microsecond=0)
    end = dt.datetime.now(dt.timezone.utc)+dt.timedelta(hours=1)
    totals = {}
    for row in modal.Workspace.from_context().billing.report(start=start,end=end,resolution='h'):
        if row.object_id in [j.get('app') for j in jobs]:
            totals[row.object_id] = totals.get(row.object_id,Decimal(0))+row.cost
    for j in jobs:
        if j.get('app') in totals:
            j['billed_usd'] = str(totals[j['app']])
    state['billed_usd'] = str(sum(totals.values())) if len(totals)==len(jobs) else None
    extra=[j for j in jobs if j['budget_phase']==6]
    if extra and all(j['billed_usd'] is not None for j in extra):
        state['v6_billed_usd']=str(sum(Decimal(j['billed_usd']) for j in extra))
    save()
    print('Billed USD',state['billed_usd'])


def launch(script, phase, gpu, seconds, spec=None):
    if phase:
        assert json.load(open('results/gate.json'))['passed'] is True
    assert subprocess.check_output(['git','-C',root,'rev-parse','HEAD'],text=True).strip()==rev
    assert not subprocess.check_output(['git','-C',root,'status','--porcelain','--','nucleo','runner','configs'])
    raw, hashes = bundle(script)
    idle()
    rate = {'L4':320,'A100-80GB':920}[gpu]
    reserve = rate*(seconds+200+90)+5000
    def used(p):
        return sum(max(j['reserved_micro_usd'], int(Decimal(j['billed_usd'] or 0)*10**6))
                   for j in jobs if j['budget_phase']==p)
    p = max(phase,1)
    if phase==6:
        spent=sum(int(Decimal(j['billed_usd'])*10**6+1) if j.get('billed_usd') is not None
                  else j['reserved_micro_usd'] for j in jobs if j['budget_phase']==6)
        if spent+reserve>3000000:
            raise RuntimeError('Incremental budget exceeded')
    else:
        assert used(p)+reserve <= [0,3000000,4000000,3000000][p]
        assert sum(map(used,[1,2,3]))+reserve <= 9996218
    label = f'planar-real-p{phase}-{len(jobs)+1}'
    dest = Path('results')/label
    dest.mkdir()
    if phase==6:
        (dest/'source').mkdir()
        for name,digest in hashes.items():
            if name.startswith(('src/v6','experiments/exp4','tests/test_v6')):
                content=Path(name).read_bytes()
                assert sha(content)==digest
                (dest/'source'/Path(name).name).write_bytes(content)
    req = dict(gpu=gpu,nucleo=phase!=3 and (spec or {}).get("mode")!="bench",weights={'nucleo_post_casp':weight},files=hashes,
               archive_sha256=sha(raw),spec=spec or {},models=rev,command=[script],timeout=seconds,
               tail=35,max_bytes=64*1024**2)
    (dest/'request.json').write_text(json.dumps(req,indent=2))
    app = modal.App(label)
    fn = app.function(image=modal.Image.from_id(image),gpu=gpu,cpu=(2.,2.),memory=(12288,16384),
                      timeout=seconds,startup_timeout=200,retries=0,min_containers=0,max_containers=1,
                      scaledown_window=2,single_use_containers=True,include_source=True)(execute_once)
    j = dict(label=label,phase=phase,budget_phase=p,gpu=gpu,timeout=seconds,retries=0,workers=1,
             time=dt.datetime.now(dt.timezone.utc).isoformat(),reserved_micro_usd=reserve,billed_usd=None)
    jobs.append(j)
    state['billed_usd'] = None
    save()
    print('Reserved USD',reserve/1e6,flush=True)
    try:
        with modal.Dict.ephemeral() as once,app.run():
            j['app'] = app.app_id
            save()
            receipt,log,data = fn.remote(label,once,req,raw)
            j['receipt'] = receipt
            save()
            assert sha(data)==receipt['output_sha256']
            (dest/'worker.log').write_text(log)
            with tarfile.open(fileobj=io.BytesIO(data)) as tar:
                tar.extractall(dest,filter='data')
            print(receipt)
    finally:
        idle()
        j['containers_on_exit'] = state['containers']
        save()
        reconcile()


if __name__ == '__main__':
    lock = open('results/cloud.lock','a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    state = json.loads(ledger.read_text()) if ledger.exists() else dict(jobs=[])
    jobs = state['jobs']
    if sys.argv[1]=='audit':
        launch('experiments/exp1_real_nucleo_audit.py',1,'A100-80GB',int(sys.argv[2]),dict(targets=sys.argv[3:]))
    elif sys.argv[1]=='flash':
        launch('experiments/flash_check.py',1,'A100-80GB',350)
    elif sys.argv[1]=='scale':
        early=json.load(open('results/phase1_real_audit.json'))['meta']['early']
        data=json.load(open(sys.argv[4]+'/bench.json'))
        cases=[[r['n'],r['method']] for r in data['rows'] if r.get('message')=='Nonfinite output' and r['depth']==48 and r['dtype']=='torch.float16' and r['method']!='dense']
        if cases:
            launch('experiments/stack_scale.py',3,sys.argv[2],int(sys.argv[3]),dict(early=early,cases=cases))
    elif sys.argv[1]=='bench':
        early=json.load(open('results/phase1_real_audit.json'))['meta']['early']
        launch('experiments/exp3_a100_l4_benchmark.py',3,sys.argv[2],int(sys.argv[3]),dict(early=early))
    elif sys.argv[1]=='fold':
        early=json.load(open('results/phase1_real_audit.json'))['meta']['early']
        launch('experiments/exp2_end2end_folding.py',2,sys.argv[2],int(sys.argv[3]),dict(early=early,targets=sys.argv[4:]))
    elif sys.argv[1]=='gate':
        launch('tests/test_nucleo_exact_dropin.py',0,'L4',420)
    elif sys.argv[1]=='billing':
        idle()
        reconcile()
