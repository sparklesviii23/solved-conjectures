from pathlib import Path
import subprocess,sys,zipfile,hashlib
p=Path(__file__).resolve().parent
r=p.parent
subprocess.run([sys.executable,p/'audit_resume.py'],check=True)
subprocess.run([sys.executable,r/'arrow08/audit.py',p/'verified-results.tsv'],check=True)
take=[p/'README.md',p/'audit_resume.py',p/'bundle.py',p/'verified-results.tsv',*sorted(p.glob('case_*.log'))]
take += [r/'arrow08'/s for s in ['README.md','four.cpp','makecases.py','audit.py','all-output.txt','driver.cpp','reference.py','reference.out','cross_mex.cpp','crosscheck.py','cross.out','path.in','star.in','positive.in','positive.out','first_move_certificate.py','first_move_certificate.out','status.log','options14.in','signatures.py']]
dest=p/'Short-Thread-Arrows-Four-Hub-Census.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 sums=[]
 for f in take:
  bb=f.read_bytes(); name=str(f.relative_to(r)); z.writestr(name,bb);sums.append(hashlib.sha256(bb).hexdigest()+'  '+name)
 z.writestr('SHA256SUMS.txt','\n'.join(sums)+'\n')
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
print(dest,dest.stat().st_size,hashlib.sha256(dest.read_bytes()).hexdigest())
