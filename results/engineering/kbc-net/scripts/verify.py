"""Verify the frozen sources and the validation artifacts. Vlad-Andrei Pomirleanu."""
import hashlib,os,json,re
from pathlib import Path
R=Path(os.environ['R'])
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
audit={}
for name in ['protected_files_sha256','sha256_before_runs']:
 lines=(R/'results/kbc_code_lock'/f'{name}.txt').read_text().splitlines()
 for row in lines:
  digest,path=row.split(maxsplit=1)
  assert sha(R/path)==digest,path
 audit[name]=len(lines)
d=json.loads(Path('results/protocol.json').read_text())
for name,h in d['splits'].items():
 assert sha(R/f'data/bench_a_{name}.pkl')==h
assert sha(Path('data/bench_a_val.pkl'))==d['splits']['val']
assert sha(R/'checkpoints/KBC-Full_seed0.safetensors')==d['checkpoint']
for path in Path('results').rglob('*.json'):
 json.dumps(json.loads(path.read_text()),allow_nan=False)
for p in [*Path('src').rglob('*'),*Path('tests').glob('*.py'),*Path('scripts').glob('*.py'),*Path('results').rglob('*.txt'),*Path('.').glob('*.md')]:
 if p.is_file():
  assert not re.search(r'(?i)\b(?:a[i]|l[l]ms?|ag[e]nts?)\b',p.read_text()),p
audit['artifacts']={str(p):sha(p) for d in ['src','scripts','tests','data'] for p in sorted(Path(d).rglob('*')) if p.is_file()}
Path('results/verification.json').write_text(json.dumps(audit,indent=2))
print({k:v for k,v in audit.items() if k!='artifacts'})
