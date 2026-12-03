"""Launch the exact verifier from isolated extracted files."""
from pathlib import Path
import sys
import subprocess
import tempfile
import zipfile

with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    with zipfile.ZipFile(sys.argv[0]) as package:
        package.extractall(root)
    cwd=root/'empty'
    cwd.mkdir()
    subprocess.run([sys.executable,'-ISB',str(root/'verify_cs.py')],cwd=cwd,check=True)
