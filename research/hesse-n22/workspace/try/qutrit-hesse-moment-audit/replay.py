"""Verify hashed inputs and replay all arithmetic checks from clean storage."""
import sys
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
here=Path(__file__).resolve().parent
def replay():
    with TemporaryDirectory(prefix="qutrit-audit-") as work:
        root=Path(work)
        for row in (here/'SHA256SUMS').read_text().splitlines():
            sha,name=row.split('  ',1)
            if Path(name).is_absolute() or '..' in Path(name).parts:raise ValueError(name)
            data=(here.parent/name).read_bytes()
            if hashlib.sha256(data).hexdigest()!=sha:raise ValueError(name)
            (root/name).parent.mkdir(parents=True,exist_ok=True)
            (root/name).write_bytes(data)
        print("PASS input hashes",flush=True)
        for folder,files in [
            ('volume-coercivity','verify'),
            ('polar-conditional-variance','verify constants'),
            ('hesse-moment-rounding','bands constants'),
            ('hesse-cone','check'),
            ('hesse-moment-audit','taylor'),
            ('active-count-curvature','check'),
            ('sharp-volume-exponent','constants signs'),
            ('d2-hesse-response','verify')]:
            for stem in files.split():
                f=root/('qutrit-'+folder)/(stem+'.py')
                print(f.relative_to(root),flush=True)
                with TemporaryDirectory(dir=work) as empty:
                    subprocess.run([sys.executable,'-IS',str(f)],check=True,cwd=empty)
        print("PASS all arithmetic replays")
if __name__=="__main__":replay()
