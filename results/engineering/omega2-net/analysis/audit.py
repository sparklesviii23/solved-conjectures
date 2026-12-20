# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent replay and deliberate mutation tests on in-memory copies."""
import sys,json,hashlib,copy,subprocess
from pathlib import Path
from unittest.mock import patch
import phase,measure,account,release_gate
from verify_omega2 import require,read,digest
from protect import check

def reject(fn):
    try:fn()
    except (ValueError,RuntimeError,AssertionError):return
    raise AssertionError('Undetected mutation')

def parity():
    for key in read('protocol/qualified.json'):
        require(phase.evaluate(key)['passed'])

def mutate():
    for state in ['initial','fitted']:
        for defect in ['repeat','gradient','output']:
            def altered(device,key):
                data=original(device,key)
                if key==state and device=='cpu':
                    row=data['val64']
                    if defect=='repeat':row['repeat'][0]=False
                    else:row[defect+'s'][next(iter(row[defect+'s']))]=1e-5
                return data
            original=phase.section
            with patch.object(phase,'section',altered):reject(parity)
    with patch.object(release_gate,'manifest',return_value='altered'):
        reject(release_gate.verify)
    for k,v in [('billed_usd','4.81'),('containers_after',1),('reserve','0')]:
        ledger=read('results/modal_ledger.json')
        ledger['jobs'][0][k]=v
        reject(lambda:account.verify(ledger,read('protocol/previous.json')))
    reject(lambda:measure.counts([dict(N=20,eligible=36,hits=2,called=1,pairs=3,false_positive=0)]))
    print('Eleven deliberate mutations rejected')

def audit():
    stamp=release_gate.verify_local()
    parity()
    mutate()
    require(check()==read("results/end.json"))
    for d in ['refit-l4','rotation-a100']:
        for name,value in read(Path('results',d,'source.json')).items():require(digest(Path(name))==value)
        for r in read(Path('results',d,'capture.json'))['payload']:
            require(r['max_abs']<1e-6 and min(r['graph']+r['eager'])>0)
    if '--final' in sys.argv:
        subprocess.run([sys.executable,'scripts/verify_omega2.py'],check=True)
        s=measure.collect()
        for label,models in s['groups'].items():
            for model,seeds in models.items():
                require(set(seeds)=={0,1,2})
                if label=='L4_R1':require(all(x['pairs']==52 for x in seeds.values()))
        for p in Path("results").glob("locked-*/*.json"):
            r=read(p)
            if 'payload' in r:
                require(r['status']=='complete')
        print('Incomplete records',len(s['gaps']))
    print(stamp)

if __name__=='__main__':audit()

