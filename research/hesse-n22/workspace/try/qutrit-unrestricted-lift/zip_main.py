"""Verify a complete continuum cover for general complex qutrit measurements."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from importlib import import_module
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

METHODS={'default':'verify_default','givens':'optimal','independent':'verify_independent','slope':'slope'}
if not __debug__:
    raise RuntimeError("Enable assertions to run this certificate.")
archive=Path(sys.argv[0]).resolve()
with ZipFile(archive) as z:
    target=F(z.read('target.txt').decode())
    if len(sys.argv)>1 and sys.argv[1]=='--band':
        name=sys.argv[2]
        data=json.loads(z.read(name))
        checked=import_module(METHODS[name.split('/')[0]]).verify(data)
        assert checked==tuple(F(data[k]) for k in ('v','ml','mh'))
        print(json.dumps([str(x) for x in checked]))
        sys.exit()
    profiles=[name for name in z.namelist() if name.split('/')[0] in METHODS and name.endswith('.json')]
    with TemporaryDirectory() as temp:
        tail_archive=Path(temp)/'tails.pyz'
        tail_archive.write_bytes(z.read('previous.pyz'))
        subprocess.run([sys.executable,'-IS',str(tail_archive)],cwd=temp,check=True)
    # The last assertion of tails.pyz establishes these two closed ranges for <=9 labels.
    intervals=[(F(0),F(44,125)),(F(5,8),F(1))]
    assert F(177,250)<target<=F(71,100)
    def run(name):
        result=subprocess.run([sys.executable,'-IS',str(archive),'--band',name],
                              text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if result.returncode:
            print('Band rejected '+name+'\n'+result.stdout,flush=True)
            return None
        lines=result.stdout.splitlines()
        print('\n'.join(lines[:-1]),flush=True)
        v,lo,hi=map(F,json.loads(lines[-1]))
        assert v>=target and 0<=lo<=hi<=1
        return lo,hi
    jobs=int(sys.argv[2]) if sys.argv[1:2]==['--jobs'] else 6
    with ThreadPoolExecutor(max_workers=jobs) as workers:
        tested=list(workers.map(run,profiles))
        intervals.extend(x for x in tested if x is not None)
    right=F(0)
    for left,end in sorted(intervals):
        assert left<=right,(right,left)
        right=max(right,end)
    assert right==1
    print('All m in [0,1] covered. Universal qutrit visibility >=',target,
          '; gain over 177/250 =',target-F(177,250),flush=True)
