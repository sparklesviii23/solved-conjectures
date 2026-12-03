"""Replay the project certificates from a standalone zipapp."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import subprocess
import sys

with TemporaryDirectory() as tmp:
    dest=Path(tmp)
    with ZipFile(sys.argv[0]) as package:
        package.extractall(dest)
    empty=dest/'empty'
    empty.mkdir()
    for name in ('verify_qutrit_moments.py','verify_selection.py','overlap_gate.py',
                 'verify_icosahedron.py','geometry/triple_pencil.py',
                 'geometry/sharp_pencil.py','descent/verify_sparsification.py',
                 'descent/verify_transfer.py','sic/verify_exchange.pyz',
                 'verify_variational.pyz'):
        subprocess.run([sys.executable,'-IS',str(dest/name)],cwd=empty,check=True)
