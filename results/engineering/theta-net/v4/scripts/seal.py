# (c) 2026 Vlad-Andrei Pomirleanu
"""A held-out decoder must verify the complete enrollment before reading a record."""
from pathlib import Path
import hashlib,json,os
from limits import ROOT,CREDIT,space
from custody import sha
LOCK=ROOT/'results/theta_v4_code_lock/sha256_before_runs.txt'
QUAL=ROOT/'results/phase1/qualification.json'
DIGEST='d36e778ab7320110aa17125ba7aa1004dd35c6fa0445a235a4982c703fca76b4'
def canonical(obj):
    return json.dumps(obj,sort_keys=True,allow_nan=False,separators=(',',':'),ensure_ascii=False)
def record(path,obj):
    data=dict(obj);data['author']=CREDIT
    raw=(json.dumps(data,sort_keys=True,allow_nan=False,indent=2,ensure_ascii=False)+'\n').encode()
    path=Path(path);space(len(raw))
    path.parent.mkdir(exist_ok=True,parents=True)
    t=path.with_suffix(path.suffix+'.saving')
    with t.open('wb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
    t.replace(path)
def read(path):
    item=json.loads(Path(path).read_bytes())
    if item.get('author')!=CREDIT:raise ValueError('Attribution')
    return item
def files():
    for d in ['src','native','scripts','protocol','tests','results/phase1']:
        for p in (ROOT/d).rglob('*'):
            if p.is_file():yield p
    for p in ROOT.iterdir():
        if p.suffix in {'.py','.sh','.cu','.cpp','.mm','.metal'}:yield p
def listing(paths):
    rows=[]
    for p in sorted(paths):
        if p.is_symlink():raise ValueError('Symbolic source')
        rows.append(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n')
    return ''.join(rows).encode()
def data_check():
    path=ROOT/'protocol/data_manifest.sha256'
    if sha(path)!=DIGEST:raise ValueError('Data roster changed')
    source=read('protocol/sources.json')
    if source['cache_bytes']>900000000 or source['archive_count']!=102:raise ValueError('Cache cap')
    if set(source['files'])!={p.name for p in (ROOT/'data').iterdir()}:raise ValueError('Data contents')
    lines=path.read_text().splitlines()
    if len(lines)!=103:raise ValueError('Data membership')
    for row in lines:
        h,f=row.split('  ',1)
        if sha(ROOT/f)!=h:raise ValueError('Archive identity '+f)
    return DIGEST
def require_test():
    if not LOCK.exists():raise PermissionError('Held-out observations are sealed')
    if LOCK.read_bytes()!=listing(files()) or not read(QUAL)['pass']:raise PermissionError('Invalid enrollment')
    return sha(LOCK)
def enroll():
    if LOCK.exists():raise FileExistsError('One enrollment')
    if not read(QUAL)['pass']:raise ValueError('Qualification')
    data_check()
    LOCK.parent.mkdir(parents=True,exist_ok=True)
    content=listing(files())
    with LOCK.open('xb') as f:f.write(content);f.flush();os.fsync(f.fileno())
    for p in [*files(),LOCK]:p.chmod(p.stat().st_mode&0o555)
    return require_test()
