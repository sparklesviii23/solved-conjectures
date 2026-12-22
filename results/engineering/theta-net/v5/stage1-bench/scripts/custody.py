# (c) 2026 Vlad-Andrei Pomirleanu
"""Physical byte custody. Files are read as opaque blocks. No data parser is used."""
import os,stat,sys,hashlib,subprocess,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CREDIT="(c) 2026 Vlad-Andrei Pomirleanu"
TREES=("planar-trimul-paper","kbc-net-release","omega-net","omega2-net","xi-net","sigma-net","theta-net","theta-net-v2","theta-net-v3","theta-net-v4","theta-tok")
PIN="261af12d0c896cb6a554492d12868d55fb04c3999de7a37db32e428090ed6f98"
PUBLIC="a748f0c5ef2ed49f02d5843cfc21473172562bd3d4538175ae100bfb5f02b1c3"
BASE=ROOT/"protocol/custody.json"
def sha(p):
    with open(p,"rb") as f:return hashlib.file_digest(f,'sha256').hexdigest()
def tree(folder,independent=frozenset()):
    h=hashlib.sha256()
    n=links=total=0
    for base,ds,fs in os.walk(folder):
        ds.sort()
        for k in sorted([q for q in ds if os.path.islink(os.path.join(base,q))]+fs):
            p=Path(base)/k
            if p in independent:continue
            r=p.relative_to(folder).as_posix().encode()
            s=p.lstat()
            if stat.S_ISLNK(s.st_mode):
                val='L'+hashlib.sha256(os.readlink(p).encode()).hexdigest()
                links+=1
            elif stat.S_ISREG(s.st_mode):
                val='F'+sha(p)
                n+=1
                total+=s.st_size
            else:continue
            h.update(len(r).to_bytes(4,"big")+r+val.encode())
    if not n:raise RuntimeError('Empty protected tree')
    return dict(author=CREDIT,files=n,links=links,bytes=total,sha256=h.hexdigest())
def verify_list(folder,path):
    p=folder/path
    b=sha(p)
    q=subprocess.run(['/sbin/sha256sum','-c',path],cwd=folder,capture_output=True)
    ok=sum(t.endswith(b': OK') for t in q.stdout.splitlines())
    if q.returncode or not ok or sha(p)!=b:raise ValueError((folder.name,path,q.stderr[:180]))
    return dict(author=CREDIT,manifest=path,sha256=b,rows=ok)
def check():
    base=ROOT.parent
    d={}
    for name in TREES:
        folder=base/name
        lists=[]
        if name=='kbc-net-release':
            for sub in ('results/engineering/kbc-net','staged/results/engineering/kbc-net'):
                lists.append(verify_list(folder/sub,'SHA256SUMS'))
        if name=='omega-net':lists.append(verify_list(folder,"SHA256SUMS"))
        if name=='omega2-net':
            for f in ('large.sha256','retry.sha256','r2.sha256','extended.sha256','omega2_code_lock/sha256_before_runs.txt'):
                lists.append(verify_list(folder,'results/'+f))
        if name in TREES[4:]:
            tag=name.replace('-net','').replace('-','_')
            lists.append(verify_list(folder,'RELEASE.sha256'))
            lists.append(verify_list(folder,'results/'+tag+'_code_lock/sha256_before_runs.txt'))
        if name=='theta-net-v3':
            if [x['sha256'] for x in lists]!=[PUBLIC,PIN] or [x['rows'] for x in lists]!=[378,251]:
                raise ValueError('Predecessor identity')
        if name in ('theta-net-v4','theta-tok'):
            pins={'theta-net-v4':['bdaf6dfab5e26170c5daff9d23b320ade8e14ed9eb402366465dcb9d559e20f6','8fd7a362a08a68dcc4987a53586533f83b11d135c90f9339471c0ab90da42dab'],
                  'theta-tok':['2ef73aea126362b0581e529e037686c805d0c3c931ff6a27a35d7041ff329077','643375c93de9caf3a14d28e2bab150dad98d032b0dbb5e60164d438e65576bd2']}
            if [x['sha256'] for x in lists]!=pins[name]:raise ValueError('Predecessor identity')
        t=tree(folder)
        d[name]=dict(**t,inventories=lists)
        print(name,t['files'],t['bytes'],t['sha256'][:16],flush=True)
    return dict(author=CREDIT,trees=d)
ARRIVAL=ROOT/'protocol/arrival.json'
def compare(current):
    prior=json.loads(BASE.read_bytes())
    independent=json.loads(ARRIVAL.read_bytes())
    name='theta-net-v2'
    folder=ROOT.parent/name
    if sha(BASE)!=independent['first']:return False
    if len(independent['files'])!=232:return False
    original=prior['trees'][name]
    full=current['trees'][name]
    if full!=independent['complete'] or original['inventories']!=full['inventories']:return False
    paths=set()
    for rec in independent['files']:
        p=folder/rec['path']
        if not (p.is_relative_to(folder) and p.suffix=='.pyc' and p.is_file() and not p.is_symlink()):return False
        if not (independent['started']<=rec['created']<independent['finished']):return False
        if p.stat().st_size!=rec['bytes'] or sha(p)!=rec['sha256']:return False
        paths.add(p)
    if len(paths)!=232 or full['files']!=original['files']+len(paths):return False
    if full['bytes']!=original['bytes']+sum(p.stat().st_size for p in paths):return False
    # The complete inventory above admits no unlisted path. Independently
    # reconstruct the first traversal to account for every original byte.
    first=tree(folder,paths)
    if any(original[k]!=v for k,v in first.items()):return False
    return all(current['trees'][k]==prior['trees'][k] for k in TREES if k!=name)
def verify():
    cur=check()
    if not compare(cur):raise RuntimeError('Historical file change')
    return sha(BASE)
if __name__=="__main__":
    if sys.argv[1:]==["--first"] and not BASE.exists():
        a=check()
        with BASE.open("x") as f:json.dump(a,f,indent=2,sort_keys=True);f.write("\n")
        BASE.chmod(0o444)
    elif not sys.argv[1:]:print("History verified",verify())
    else:raise SystemExit("Existing custody")
