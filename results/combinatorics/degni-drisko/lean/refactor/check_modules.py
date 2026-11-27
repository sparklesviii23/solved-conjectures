from pathlib import Path
import re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
Path('check-out/GrayNecklaces').mkdir(parents=True, exist_ok=True)
mods = {p.stem:p for p in Path('GrayNecklaces').glob('*.lean') if p.stem != 'Audit'}
deps = {n:set(re.findall(r'import GrayNecklaces\.(\w+)', p.read_text())) for n,p in mods.items()}
pending=set(mods)
passed=set()
def invoke(n):
 p=mods[n]
 obj = Path('check-out') / p.with_suffix('.olean')
 files = [p] + [Path('check-out') / mods[d].with_suffix('.olean') for d in deps[n]]
 if '--force' not in sys.argv and obj.exists() and all(f.stat().st_mtime <= obj.stat().st_mtime for f in files):
  return n, 0, '(already checked, up to date)'
 r=subprocess.run(['lean', '-DautoImplicit=false', '-o', f'check-out/{p.with_suffix(".olean")}', str(p)], capture_output=True, text=True)
 return n,r.returncode,r.stdout+r.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 while pending:
  ready=sorted(n for n in pending if deps[n]<=passed)
  if not ready: raise SystemExit(f'stalled: {sorted(pending)}')
  for n,code,result in pool.map(invoke,ready):
   print(f'{n}: {code}\n{result}',flush=True)
   pending.remove(n)
   if code==0: passed.add(n)
