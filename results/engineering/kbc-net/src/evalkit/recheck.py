"""Recheck the frozen arrays and invariants. Vlad-Andrei Pomirleanu."""
import subprocess,json,time
from pathlib import Path
out={}
for name,args in [('tests',['-m','pytest','tests/test_cuda.py','-q','--tb=short']),('parity',['parity.py','cuda'])]:
 run=subprocess.run(['python',*args],capture_output=True,text=True)
 out[name]=dict(exit_code=run.returncode,output=run.stdout,errors=run.stderr[-1200:])
for p in Path("results").glob('*cuda.json'):
 out[p.stem]=json.loads(p.read_text())
print(json.dumps(out,allow_nan=False))
