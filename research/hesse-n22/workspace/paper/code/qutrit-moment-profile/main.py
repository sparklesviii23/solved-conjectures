"""Standalone exact qutrit replay. Requires standard Python with assertions enabled."""
import ast
import json
import subprocess
import sys
from fractions import Fraction as F
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

def main():
    if not __debug__ or sys.argv[1:] not in ([],['--new-only']):
        raise SystemExit('Use python3 -IS verify_moment_profile.pyz [--new-only]')
    full=len(sys.argv)==1
    with TemporaryDirectory() as tmp, ZipFile(sys.argv[0]) as z:
        work=Path(tmp)
        prior=work/'prior.pyz'
        prior.write_bytes(z.read('prior.pyz'))
        base=work/'base.pyz'
        with ZipFile(prior) as old:
            base.write_bytes(old.read('baseline.pyz'))
        blank=work/'empty'
        blank.mkdir()
        # The prior executable independently checks the inherited coverage endpoints.
        args=[] if full else ['--new-only']
        child=subprocess.run([sys.executable,'-IS',prior,*args],check=True,cwd=blank,
                             stdout=subprocess.PIPE,text=True)
        print(child.stdout,end='',flush=True)
        inherited=[]
        for line in child.stdout.splitlines():
            if line.startswith('At ') and ' covered closed intervals ' in line:
                left,right=line.split(' covered closed intervals ')
                level=F(left.split()[1])
                inherited.extend((level,F(a),F(b)) for a,b in ast.literal_eval(right))
        assert {x[0] for x in inherited}==set(map(F,['.715','.725','.735','.75']+(['.708'] if full else [])))
        sys.path.extend([str(prior),str(base)])
        import rows, near_sic, bounded, fixtures, binary_cut, shared_tuple, weight_band, tomography
        from slope import verify
        from audit import merge
        rows.verify()
        binary_cut.verify()
        near_sic.verify()
        bounded.verify()
        shared_tuple.verify()
        tomography.verify()
        for profile in json.loads(z.read('weights.json')):
            weight_band.verify(profile)
        fixtures.replay_fixtures((k,json.loads(z.read(k))) for k in sorted(z.namelist()) if k.startswith('fixtures/'))
        for k in sorted(z.namelist()):
            if k.startswith('cert/'):
                inherited.append(verify(json.loads(z.read(k))))
        for v in map(F,['.75','.735','.725','.715']+(['.708'] if full else [])):
            ranges=merge(inherited,v)
            print('Verified trace-only coverage at',v,[(str(a),str(b)) for a,b in ranges],flush=True)
        if full:
            assert merge(inherited,F('.708'))==[(0,1)]
            print('Gap-free qutrit bound verified at 177/250.')
if __name__=='__main__':
    main()
