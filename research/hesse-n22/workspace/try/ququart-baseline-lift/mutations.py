"""Negative controls for verify_ququart_lift.pyz. Each mutated archive must be REJECTED.
Usage: python3 -IS mutations.py ARCHIVE QUTRIT_REPLAY_PY QUTRIT_DATA_GZ
"""
import sys, json, os, subprocess, tempfile, shutil
from zipfile import ZipFile, ZIP_DEFLATED

arc, rep, dat = sys.argv[1:4]
src = ZipFile(arc)
names = src.namelist()
bands = sorted(n for n in names if n.startswith('bands/'))


def rebuild(path, change):
    with ZipFile(path, 'w', ZIP_DEFLATED) as z:
        for n in names:
            data = src.read(n)
            data = change(n, data)
            if data is not None:
                z.writestr(n, data)


def band_edit(target, fn):
    def change(n, data):
        if n != target:
            return data
        d = json.loads(data); fn(d); return json.dumps(d).encode()
    return change


def bump_node(d):  # lower every node's constant coefficient (A) by 1e-4
    for row in d['values']:
        row[0] -= d['scale']//10000


def raise_v(d):
    from fractions import Fraction as F
    d['v'] = str(F(d['v'])+F(1, 100))


def no_extra(d):  # drop the new planted term (alpha-b)(1-x)s_j
    d['extra'] = False


def old_v3(d):  # planted ray with the old qutrit bound 7/10
    d['v3'] = '7/10'


def over_v3(d):
    d['v3'] = '777/1000'


def eta_up(d):
    from fractions import Fraction as F
    d['eta'] = str(min(F(1), F(d['eta'])+F(1, 10))); d['beta'] = str(F(1)-F(d['eta']))


def drop_mu(d):
    d['moments'][0] = abs(d['moments'][0])+1


mid = bands[len(bands)//2]
tight = 'bands/121-200_41-50_17-20.json'
cases = [
    ('drop a middle band (coverage gap)', lambda n, d: None if n == mid else d),
    ('lower all node constants by 1e-4 (tight band)', band_edit(tight, bump_node)),
    ('tight band without new planted term', band_edit(tight, no_extra)),
    ('tight band with old qutrit visibility 7/10', band_edit(tight, old_v3)),
    ('claim band at v+1/100 (fewer margins)', band_edit(bands[-1], raise_v)),
    ('use uncertified qutrit visibility 777/1000', band_edit(bands[0], over_v3)),
    ('positive mu (invalid row moment)', band_edit(bands[1], drop_mu)),
    ('raise small-tail m0 by 1/20', lambda n, d: d.replace(b'M0 = F(', b'M0 = F(1,20) + F(') if n == '__main__.py' else d),
]
tmp = tempfile.mkdtemp()
ok = 0
for k, (label, change) in enumerate(cases):
    path = os.path.join(tmp, 'm%d.pyz' % k)
    rebuild(path, change)
    r = subprocess.run([sys.executable, '-IS', path, rep, dat], capture_output=True, text=True, cwd=tmp)
    rejected = r.returncode != 0
    ok += rejected
    tail = (r.stderr.strip().splitlines() or [''])[-1][:110]
    print('%-45s %s  %s' % (label, 'REJECTED' if rejected else 'ACCEPTED (BAD)', tail), flush=True)
# hash mutation on the qutrit data
bad = os.path.join(tmp, 'v763.gz'); shutil.copy(dat, bad)
with open(bad, 'ab') as f:
    f.write(b'\0')
r = subprocess.run([sys.executable, '-IS', arc, rep, bad], capture_output=True, text=True, cwd=tmp)
ok += r.returncode != 0
print('%-45s %s' % ('tampered v763.gz (one appended byte)', 'REJECTED' if r.returncode else 'ACCEPTED (BAD)'))
shutil.rmtree(tmp)
print('%d of %d mutations rejected' % (ok, len(cases)+1))
assert ok == len(cases)+1
