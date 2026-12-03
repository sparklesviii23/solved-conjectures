"""Replay a snapshot from an empty working directory and publish its complete log."""
from pathlib import Path
from tempfile import TemporaryDirectory, NamedTemporaryFile
import hashlib,subprocess,sys
root=Path(__file__).resolve().parent
source=root/'verify_qutrit_075.pyz'
mode=next((key for key in ('all','pair-only') if '--'+key in sys.argv[1:]),'')
log=root/('replay'+('-'+mode if mode else '')+'.txt')
with TemporaryDirectory() as temporary:
    archive=Path(temporary)/source.name
    raw=source.read_bytes()
    archive.write_bytes(raw)
    work=Path(temporary)/'empty'
    work.mkdir()
    with NamedTemporaryFile(dir=root,prefix='.replay-',mode='w',delete=False) as out:
        scratch=Path(out.name)
        out.write('Python '+sys.version.split()[0]+' -IS; empty working directory; SHA-256 '+hashlib.sha256(raw).hexdigest()+'\n')
        out.flush()
        result=subprocess.run([sys.executable,'-IS',archive,*sys.argv[1:]],cwd=work,stdout=out,stderr=subprocess.STDOUT)
    if result.returncode:
        scratch.replace(log.with_suffix('.failed.txt'))
        result.check_returncode()
    scratch.replace(log)
print(log,'passed',flush=True)
