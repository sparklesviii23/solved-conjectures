"""Replay selected archived continuum certificates after changing the visibility and trace endpoint."""
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
import importlib
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor

HERE=Path(__file__).resolve().parent
ARCHIVE=HERE.parent/'qutrit-075'/'verify_qutrit_075.pyz'
BASE=F(177,250)
METHODS={'default':'verify_default','givens':'optimal','independent':'verify_independent','slope':'slope'}

def lift(data,target,shift_trace=False):
    if shift_trace:
        ratio=(3/(1-BASE)-2)/(3/(1-target)-2)
        data['ml']=str(ratio*F(data['ml']))
        data['mh']=str(ratio*F(data['mh']))
        data['S'][0]=str(min(F(data['S'][0]),F(data['ml'])))
    data['v']=str(target)
    need=(3/(1-target)-2)*F(data['mh'])
    data['S'][-1]=str(max(F(data['S'][-1]),need))
    return data

def check(arg):
    name,target,rows_only=arg
    started=time.monotonic()
    sys.path.insert(0,str(ARCHIVE))
    with ZipFile(ARCHIVE) as z:
        data=lift(json.loads(z.read(name)),target)
        method=METHODS[name.split('/')[0]]
        try:
            if rows_only:
                source=z.read(method+'.py').decode().replace('    count=0\n','    return\n    count=0\n',1)
                ns={'__name__':method};exec(compile(source,method,'exec'),ns)
                ns['verify'](data)
            else:
                v,l,h=importlib.import_module(method).verify(data)
                assert (v,l,h)==(target,F(data['ml']),F(data['mh']))
        except (ArithmeticError,AssertionError,KeyError) as e:
            return name,'FAILED',str(e)[:300]
    return name,'PASS',round(time.monotonic()-started,2)

def selected():
    with ZipFile(ARCHIVE) as z:
        return [name for name in json.loads(z.read('selected.json')) if name in z.namelist()
                and F(json.loads(z.read(name))['v'])==BASE]

if __name__=='__main__':
    from argparse import ArgumentParser
    p=ArgumentParser();p.add_argument('target',type=F);p.add_argument('--rows',action='store_true')
    p.add_argument('--jobs',type=int,default=8);p.add_argument('--filter',default='')
    a=p.parse_args()
    names=[n for n in selected() if a.filter in n]
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        from concurrent.futures import as_completed
        fs=[pool.submit(check,(n,a.target,a.rows)) for n in names]
        for f in as_completed(fs): print(*f.result(),flush=True)
