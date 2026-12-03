"""Package the rational records, then replay with isolated Python from /tmp."""
import hashlib
from pathlib import Path
import subprocess
import sys
import zipfile

root = Path(__file__).resolve().parent
archive = root/'verify_two_pair_family.pyz'
with zipfile.ZipFile(archive,'w') as bundle:
    for name in ('enclose.py','geometry.py','verify.py','corners.json.gz'):
        bundle.writestr(zipfile.ZipInfo(name),(root/name).read_bytes())
    bundle.writestr(zipfile.ZipInfo('__main__.py'),'from verify import main\nmain()\n')
print('BUNDLE_SHA256',hashlib.sha256(archive.read_bytes()).hexdigest(), flush=True)
for mutation in ('','omit','slot','sign','residual','overclaim'):
    result=subprocess.run([sys.executable,'-IS',str(archive)]+([mutation] if mutation else []),
                          cwd='/tmp',text=True,capture_output=True)
    if not mutation:
        if result.returncode:raise RuntimeError(result.stderr)
        print(result.stdout,end='',flush=True)
    elif result.returncode and 'AssertionError' in result.stderr:
        print('MUTATION_REJECTED',mutation,flush=True)
    else:
        raise RuntimeError(f'Mutation check failed for {mutation}: {result.stderr}')
