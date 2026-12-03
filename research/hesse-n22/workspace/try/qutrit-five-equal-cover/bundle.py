"""Bundle the checker with its actual corner records and replay it from /tmp."""
import hashlib
from pathlib import Path
import subprocess
import sys
import zipfile
p=Path(__file__).resolve().parent
archive=p/'verify_equal_five.pyz'
with zipfile.ZipFile(archive,'w') as z:
    for name in ('cover.py','verify.py','corners.json.gz'):
        z.writestr(zipfile.ZipInfo(name),(p/name).read_bytes())
    z.writestr(zipfile.ZipInfo('__main__.py'),'from verify import main\nmain()\n')
print('BUNDLE_SHA256',hashlib.sha256(archive.read_bytes()).hexdigest(),flush=True)
for mutation in ('','omit','slot','cancel','overclaim'):
    result=subprocess.run([sys.executable,'-IS',str(archive)]+([mutation] if mutation else []),
                          cwd='/tmp',text=True,capture_output=True)
    if mutation:
        if result.returncode==0 or 'AssertionError' not in result.stderr:
            raise RuntimeError(f'Mutation check failed for {mutation}: {result.stderr}')
        print('MUTATION_REJECTED',mutation,flush=True)
    elif result.returncode:
        raise RuntimeError(result.stderr)
    else:print(result.stdout,end='',flush=True)
