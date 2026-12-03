"""Portable replay of the exact seven-ray results; Python 3 -IS."""
from pathlib import Path
import tempfile,sys,json,zipfile,subprocess
from fractions import Fraction as F
archive=Path(sys.argv[0]).resolve()
if not __debug__:raise RuntimeError('Assertions must be enabled.')
if archive.suffix!='.pyz':sys.path.insert(0,str(archive.parent))
import certificates,sharp,uniform
def blob(name):
    if archive.suffix=='.pyz':
        with zipfile.ZipFile(archive) as z:return z.read(name)
    if name=='statement1.pyz':return (archive.parent.parent/'qutrit-dstar-and-k7/verify_k7_statement1.pyz').read_bytes()
    return (archive.parent/name).read_bytes()
def run(m=None):
    if m is None:
        with tempfile.TemporaryDirectory(dir='/tmp') as tmp:
            p=Path(tmp)/'statement1.pyz';p.write_bytes(blob(p.name))
            subprocess.run([sys.executable,'-IS',str(p)],cwd=tmp,check=True)
    uniform.check(m)
    certificates.hesse(json.loads(blob('hesse-blocks.json')),m)
    sharp.check(json.loads(blob('hesse-sharp.json')),m)
    certificates.barrier(json.loads(blob('library-barrier.json')),m)
if __name__=='__main__':
    modes=['fidelity','tile','slot','threshold','balance','conditioning','cost','omit-rotation']
    if sys.argv[1:]==['--mutations']:
        for m in modes:
            p=subprocess.run([sys.executable,'-IS',str(archive),m],capture_output=True,text=True,cwd='/tmp')
            assert p.returncode and 'AssertionError' in p.stderr,(m,p.stdout,p.stderr)
            print('REJECTED',m,flush=True)
    else:
        assert len(sys.argv)==1 or (len(sys.argv)==2 and sys.argv[1] in modes)
        run(sys.argv[1] if len(sys.argv)>1 else None)
