# (c) 2026 Vlad-Andrei Pomirleanu
"""Read all protected bytes in place. Never follow a link when taking inventory."""
from pathlib import Path
import os,json,hashlib,stat,struct,gzip
from limits import ROOT,CREDIT,space
BENCH=ROOT.parent/'schur-operator-bench'
TREES=('planar-trimul-paper','kbc-net-release','omega-net','omega2-net','xi-net','sigma-net',
       'theta-net','theta-net-v2','theta-net-v3','theta-net-v4','theta-tok',BENCH.name,'schur-operator-v2')
BASE=ROOT/'protocol/custody.json'
INDEX=ROOT/'protocol/custody.bin'
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def fail(err):raise err
def scan(emit):
    emit((CREDIT+'\n').encode())
    trees={}
    for i,name in enumerate(TREES):
        root=ROOT.parent/name
        count=links=total=dirs=0;h=hashlib.sha256()
        for d,groups,files in os.walk(root,onerror=fail):
            groups.sort()
            for item in sorted(files+groups):
                p=Path(d)/item;r=p.relative_to(root).as_posix().encode()
                st=p.lstat()
                if stat.S_ISREG(st.st_mode):
                    size=st.st_size;tag=b'F';body=bytes.fromhex(sha(p))
                    total+=size;count+=1
                elif stat.S_ISLNK(st.st_mode):
                    target=os.fsencode(os.readlink(p));size=len(target);tag=b'L'
                    body=hashlib.sha256(target).digest();links+=1
                elif stat.S_ISDIR(st.st_mode):
                    dirs+=1;size=0;body=bytes(32);tag=b'D'
                else:raise ValueError('Non-regular entry')
                if tag!=b'D':
                    final=p.lstat()
                    if (st.st_size,st.st_mtime_ns)!=(final.st_size,final.st_mtime_ns):
                        raise RuntimeError('File changed during scan')
                entry=bytes([i])+tag+struct.pack('>Q',size)+hashlib.sha256(r).digest()+body
                h.update(entry);emit(entry)
        if count==0:raise ValueError('Empty directory')
        trees[name]=dict(author=CREDIT,files=count,links=links,bytes=total,directories=dirs,sha256=h.hexdigest())
        print('Custody',name,count,total,h.hexdigest()[:16],flush=True)
    return dict(author=CREDIT,trees=trees)
def enroll():
    if BASE.exists() or INDEX.exists():raise ValueError('Existing custody record')
    space(16000000)
    with INDEX.open('xb') as f:x=scan(f.write)
    x['inventory']=sha(INDEX)
    with BASE.open('x') as out:json.dump(x,out,sort_keys=True,indent=2);out.write('\n')
    INDEX.chmod(0o444);BASE.chmod(0o444)
def check():
    expected=json.loads(BASE.read_bytes())
    if sha(INDEX)!=expected['inventory']:raise ValueError('Initial digest')
    h=hashlib.sha256()
    cur=scan(h.update);cur['inventory']=h.hexdigest()
    if expected!=cur:raise ValueError('Protected inventory changed')
    return cur
def compare(value,expected):
    if value!=expected:raise ValueError('Protected file digest')
def pinned(p):
    if not hasattr(pinned,'items'):
        if sha(INDEX)!=json.loads(BASE.read_bytes())['inventory']:raise ValueError('Initial digest')
        with INDEX.open('rb') as f:
            if f.readline()!=(CREDIT+'\n').encode():raise ValueError('Inventory credit')
            pinned.items={}
            while r:=f.read(74):
                if r[:2]==bytes([11])+b'F':pinned.items[r[10:42]]=r[42:].hex()
    key=hashlib.sha256(p.relative_to(BENCH).as_posix().encode()).digest()
    val=pinned.items[key]
    compare(sha(p),val)
    return val

V2=ROOT.parent/'schur-operator-v2'
V2_RELEASE='bed013c1baa7749931d9693a4acf3d73748eff4f2e82498e027959fd89368227'
def previous():
    path=V2/'RELEASE.sha256'
    compare(sha(path),V2_RELEASE)
    lines=path.read_text().splitlines()
    compare(lines[0],'# '+CREDIT)
    recorded={}
    for line in lines[1:]:
        digest,rel=line.split('  ',1)
        if rel in recorded or (V2/rel).is_symlink() or not (V2/rel).resolve().is_relative_to(V2):
            raise ValueError('Invalid entry')
        compare(sha(V2/rel),digest)
        recorded[rel]=digest
    observed={p.relative_to(V2).as_posix() for p in V2.rglob('*') if p.is_file() and p!=path and not p.is_relative_to(V2/'.work')}
    compare(len(recorded),487)
    compare(set(recorded),observed)
    return recorded
