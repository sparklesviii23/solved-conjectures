"""Replay integer and rational certificates. Run as a zipapp with python3 -IS."""
import sys,json,subprocess
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
if not __debug__:
    raise RuntimeError('This proof uses assertions. Enable them before running.')
from conditional import verify as conditional
from upper import verify as upper
from verify_collision import verify_band
from verify_mixed import verify_mixed
from verify_tail import check,CASES

def child(z,name):
    with TemporaryDirectory() as temp:
        archive=Path(temp)/name
        archive.write_bytes(z.read(name))
        subprocess.run([sys.executable,'-IS',str(archive)],cwd=temp,check=True)

with ZipFile(sys.argv[0]) as z:
    prefix='pair-' if '--pair-only' in sys.argv else ''
    target=F(json.loads(z.read(prefix+'target.json')))
    verify_mixed()
    child(z,'fixture.pyz')
    child(z,'previous.pyz')
    intervals=[(F('.71'),F(0),F('.352')),(F('.71'),F('.625'),F(1))]
    intervals.extend(check(row) for row in CASES)
    intervals.extend(verify_band(row) for row in json.loads(z.read("collision.json")))
    tail=F(0)
    for _,a,b in sorted(r for r in intervals if r[0]==F(3,4)):
        assert a<=tail
        tail=max(tail,b)
    assert tail>=F(1953,10000)
    chosen=set(json.loads(z.read(prefix+'selected.json')))
    for name in z.namelist():
        if name not in chosen and '--all' not in sys.argv:continue
        tag=name.split('/')[0]
        if prefix and tag=='independent':continue
        if tag in ('middle','refit'):verify=conditional
        elif tag=='slope':from slope import verify
        elif tag=='upper':verify=upper
        elif tag=='refined':from refined import verify
        elif tag=='default':from verify_default import verify
        elif tag=='givens':from optimal import verify
        elif tag=='independent':from verify_independent import verify
        else:continue
        intervals.append(verify(json.loads(z.read(name))))
    right=F(0)
    for lo,hi in sorted((lo,hi) for v,lo,hi in intervals if v>=target):
        assert 0<=lo<=hi<=1 and lo<=right,('coverage gap',right,lo)
        right=max(right,hi)
    assert right==1
    if '--all' in sys.argv:
        for level in [F('0.7075'),F('.708'),F('.71'),F('.75')]:
            merged=[]
            for a,b in sorted((a,b) for v,a,b in intervals if v>=level):
                if merged and a<=merged[-1][1]:merged[-1][1]=max(b,merged[-1][1])
                else:merged.append([a,b])
            print('Verified trace intervals at',level, [[str(a),str(b)] for a,b in merged],flush=True)
    if 'poles.pyz' in z.namelist():child(z,'poles.pyz')
print('Certified unrestricted finite complex qutrit visibility',target,'gain over 141/200',target-F(141,200),flush=True)
