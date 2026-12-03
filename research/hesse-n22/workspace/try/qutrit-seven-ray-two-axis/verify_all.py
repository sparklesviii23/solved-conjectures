"""Run each isolated standard-library certificate in a temporary directory."""
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

BASE = Path(sys.argv[0]).resolve()
CHECKS = ('cpu_witness.pyz', 'fixed_flag.pyz', 'cpu_flag.pyz', 'uniform_trines.pyz',
          'fixed_hesse.pyz', 'uniform_verify.py', 'fixed_verify.pyz')
if not __debug__ or sys.argv[1:] not in ([], ['--mutations']):
    raise SystemExit('Run with python3 -IS and optional --mutations.')
with tempfile.TemporaryDirectory() as work:
    for name in CHECKS:
        if BASE.suffix == '.pyz':
            with zipfile.ZipFile(BASE) as package:
                data = package.read(name)
        else:
            data = BASE.with_name(name).read_bytes()
        path = Path(work) / name
        path.write_bytes(data)
        print(f'Checking {name}', flush=True)
        subprocess.run([sys.executable, '-IS', str(path), *sys.argv[1:]], cwd=work, check=True)
print('All seven standalone checks passed.')
