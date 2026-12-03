"""Bundle the verified Givens bands as a zero-dependency zipapp."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

HERE = Path(__file__).resolve().parent

MAIN = """
import json
from fractions import Fraction as F
import sys
from zipfile import ZipFile

from optimal import verify
from star_base import STAR, check, parameters

if not __debug__:
    raise RuntimeError("Enable assertions.")
check(parameters(STAR), F(2703, 4000), True)
with ZipFile(sys.argv[0]) as archive:
    results = [verify(json.loads(archive.read(filename)))
               for filename in sorted(archive.namelist())
               if filename.startswith('profiles/') and filename.endswith('.json')]
if not results:
    raise ArithmeticError('No rational profiles in the archive')
for v, lo, hi in sorted(results):
    print('Certified band', v, lo, hi)
"""

with TemporaryDirectory(dir=HERE) as work:
    temporary = Path(work) / 'verify_pair_075.pyz'
    with ZipFile(temporary, 'w', ZIP_DEFLATED) as archive:
        archive.writestr('__main__.py', MAIN)
        for filename in ('optimal.py', 'pairs.py', 'star_base.py'):
            archive.write(HERE / filename, filename)
        archive.write(HERE / 'Pair.md', 'notes/Pair.md')
        for profile in sorted((HERE / 'profiles').glob('*.json')):
            archive.write(profile, f'profiles/{profile.name}')
    temporary.replace(HERE / temporary.name)
