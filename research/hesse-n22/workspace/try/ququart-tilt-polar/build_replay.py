"""Package the exact ququart lift into one standalone zip (stdlib only at replay time).
Usage: python3 build_replay.py V M0 A B r bandsdir out.pyz
"""
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

here = Path(__file__).resolve().parent
V, M0, A, B, r, bands, out = sys.argv[1:8]

driver = r'''"""Exact replay: unrestricted ququart projective simulability at visibility V4.

usage: python3 -IS replay.pyz QUTRIT_REPLAY_PY QUTRIT_DATA_GZ
The two arguments are try/qutrit-residual-compression/replay.py and v763.gz,
the exact proof of v3 >= 763/1000 that the planted-ray strategy uses as a black box.
Their SHA-256 digests are pinned below and the qutrit proof is re-run.
"""
import json, sys, subprocess, hashlib
from zipfile import ZipFile
from fractions import Fraction as F
if not __debug__: raise RuntimeError('Enable assertions.')
from verify4 import small_tail, verify, ADAPTIVE, poly4, angular_bound
from star_reference import certify_box
V4 = F(%(V)r); M0 = F(%(M0)r); V3 = F(763, 1000)
PIN = {'replay.py': '68b53043f788b92707cf3e5712a70274e5e4ff12fd6964e48fea6d27697d012e',
       'v763.gz': 'd20fb49e01a3b5ce7e76dd0abdfa980ac31ec253cdfd28185ac2a6bb00f5077c'}
assert len(sys.argv) == 3, __doc__
for path, key in zip(sys.argv[1:], ('replay.py', 'v763.gz')):
    digest = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    assert digest == PIN[key], 'qutrit dependency %%s has wrong SHA-256 %%s' %% (key, digest)
    print('qutrit dependency', key, 'sha256', digest, 'ok', flush=True)
run = subprocess.run([sys.executable, '-IS', sys.argv[1], sys.argv[2], '763/1000'], capture_output=True, text=True)
assert run.returncode == 0 and run.stdout.strip().endswith('PASS'), 'qutrit 763/1000 replay failed'
print('Qutrit dependency replay:', run.stdout.strip().splitlines()[-2], '/ PASS', flush=True)
print('Unrestricted qutrit projective simulability certified at 763/1000 (dependency)', flush=True)
assert ADAPTIVE[-1] >= 0
for order in [1,2,3,0]:
    n = certify_box(ADAPTIVE,order,True,4)
    print("Order",order,"Bernstein leaves",n,flush=True)
print("Raw ternary visibility", poly4(V4)[0],flush=True)
print("Polar square root slack",angular_bound(V4),flush=True)
small_tail(V4, M0, F(%(A)r), F(%(B)r), F(%(r)r))
with ZipFile(sys.argv[0]) as arc:
    names = sorted(n for n in arc.namelist() if n.startswith('bands/'))
    bands = [verify(json.loads(arc.read(n)), V3) for n in names]
bands = [(lo, hi) for v, lo, hi in bands if v == V4]
end = M0
for lo, hi in sorted(bands):
    if lo <= end: end = max(end, hi)
assert end >= 1, 'bands do not cover [m0, 1]: stop at %%s' %% end
print('Verified physical ququart contacts at', V4, 'with minimum trace in [0,', M0, '] (tail) and [', M0, ', 1] (', len(bands), 'bands)')
print('Unrestricted ququart projective simulability certified at %%s.' %% V4)
''' % dict(V=V, M0=M0, A=A, B=B, r=r)

class Archive(ZipFile):
    def writestr(self,name,data):
        super().writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
with Archive(out, 'w') as z:
    z.writestr('__main__.py', driver)
    for f in ('verify4.py', 'pair_tools.py', 'star_reference.py', 'star_base.py'):
        z.writestr(f, (here/f).read_bytes())
    for f in sorted(Path(bands).glob('*.json')):
        z.writestr('bands/'+f.name, f.read_bytes())
print('wrote', out)
