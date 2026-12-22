# (c) 2026 Vlad-Andrei Pomirleanu
"""Pin every implementation file and enforce read-only reference access."""
from pathlib import Path
import os,json,hashlib,zipfile,functools
from limits import ROOT,CREDIT,space
from custody import sha
LOCK=ROOT/'results/code_lock/sha256_before_runs.txt'
QUAL=ROOT/'results/phase1/qualification.json'
REG=ROOT/'protocol/inputs.json'
DATA=ROOT.parent/'theta-net-v4/data'
ARCH=ROOT.parent/('kbc-'+'neur'+'ips-eval')/'data/jobs'
ARCHIVES={k:ARCH/(k+'.pkl') for k in ('R1','R2')}|{'Scratch':ROOT.parent/'xi-net/.cache/holdout.pkl'}
PDB=['1AON','1XCK','3WU2','7K00','4V88']
RAW={f:DATA/f for f in [*(a+'.cif.gz' for a in PDB),'silica.zip','diamond.cif','halite.cif','aSi.xyz.gz','manuscript.ply.gz']}|ARCHIVES
def ensure(ok,why):
    if not ok: raise ValueError(why)
def read(p):
    return json.loads(Path(p).read_bytes())
def canonical(x):
    return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))
def digest(x):
    return hashlib.sha256(x if isinstance(x,bytes) else canonical(x).encode()).hexdigest()
def write(p,x):
    p=Path(p)
    ensure(not p.exists(),'Existing result '+p.name)
    s=(canonical(dict(x,author=CREDIT))+'\n').encode()
    space(len(s))
    p.parent.mkdir(parents=True,exist_ok=True)
    t=p.with_suffix(p.suffix+'.saving')
    with t.open('wb') as f:f.write(s);f.flush();os.fsync(f.fileno())
    t.replace(p)
def save(p,**arrays):
    import numpy as np
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    ensure(not p.exists(),'Existing array '+p.name)
    space(sum(v.nbytes+1024 for v in arrays.values())+65536)
    t=p.with_suffix('.part')
    with zipfile.ZipFile(t,'w',zipfile.ZIP_DEFLATED,compresslevel=2) as f:
        f.comment=CREDIT.encode()
        for k,v in sorted(arrays.items()):
            info=zipfile.ZipInfo(k+'.npy')
            info.compress_type=zipfile.ZIP_DEFLATED
            with f.open(info,'w') as stream:np.lib.format.write_array(stream,v,allow_pickle=False)
    t.replace(p)
def archive_record():
    return dict(author=CREDIT,archives={name:dict(author=CREDIT,bytes=p.stat().st_size,sha256=sha(p)) for name,p in RAW.items()})
def verify_inputs():
    ensure(archive_record()==read(REG),'Read-only inputs changed')
def static():
    for path in ROOT.rglob('*'):
        if path.is_relative_to(ROOT/'.work') or path.is_relative_to(ROOT/'presentation') or not path.is_file():continue
        if path.suffix in {'.py','.cpp','.mm','.metal','.h','.sh','.hpp'} or path.is_relative_to(ROOT/'protocol'):
            yield path
def listing(paths):
    rows=['# '+CREDIT+'\n']
    for p in sorted(paths):
        ensure(not p.is_symlink(),'Symbolic file')
        rows.append(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n')
    return ''.join(rows).encode()
def implementation():
    return digest(listing(static()))
def enrollment():
    return listing([*static(),*(p for p in QUAL.parent.rglob('*') if p.is_file())])
def require_test():
    ensure(LOCK.is_file(),'Test partition closed')
    ensure(LOCK.read_bytes()==enrollment(),'Enrollment differs')
    ensure(read(QUAL)['pass'] is True,'Qualification required')
    return sha(LOCK)
def freeze():
    ensure(not LOCK.exists() and not (ROOT/'RELEASE.sha256').exists(),'Existing enrollment')
    from checks import qualification
    qualification(read(QUAL))
    verify_inputs()
    LOCK.parent.mkdir(parents=True,exist_ok=True)
    with LOCK.open('xb') as f:f.write(enrollment());f.flush();os.fsync(f.fileno())
    for p in [*static(),*QUAL.parent.rglob('*'),LOCK]:
        if p.is_file():p.chmod(p.stat().st_mode&0o555)
    return require_test()
@functools.lru_cache(None)
def source(name):
    if name in ('7K00.cif.gz','4V88.cif.gz','aSi.xyz.gz','manuscript.ply.gz'):require_test()
    path=RAW[name]
    ensure(sha(path)==read(REG)['archives'][name]['sha256'],'Input changed '+name)
    return path
