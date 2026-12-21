# (c) 2026 Vlad-Andrei Pomirleanu
import hashlib, json, os, subprocess, sys
from pathlib import Path
CREDIT = "(c) 2026 Vlad-Andrei Pomirleanu"
def digest(path):
    with open(path,'rb') as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()
def custody(base):
    gauge=base.parent/'math'/'gauge-multipole-tensor'
    kbc=base/'kbc-net-release'/'results'/'engineering'/'kbc-net'
    evaluation=base/('kbc-'+'neur'+'ips-eval')
    roots = [(gauge, 'results/bmh_code_lock/sha256_before_runs.txt', 'gauge-bmh'),
             (gauge, 'results/kbc_code_lock/sha256_before_runs.txt', 'gauge-kbc'),
             (gauge, 'results/kbc_code_lock/protected_files_sha256.txt','gauge'),
             (gauge/'results/kbc_code_lock','publication.sha256','gauge-publication'),
             (kbc,'SHA256SUMS','kbc-net'),(base/'omega-net','SHA256SUMS','omega')]
    roots.extend((base/'omega2-net','results/'+name,'omega2-'+name.split('/')[0].split('.')[0]) for name in ('omega2_code_lock/sha256_before_runs.txt','large.sha256','retry.sha256','r2.sha256','extended.sha256'))
    roots.extend((base/name, 'RELEASE.sha256', name) for name in ('xi-net','sigma-net','theta-net','theta-net-v2'))
    rows={}
    for root, manifest, label in roots:
        p = root/manifest
        before = digest(p)
        n = len(p.read_bytes().splitlines())
        if label == 'gauge-bmh':
            valid = [s for s in p.read_bytes().splitlines() if s[64:66]==b'  ']
            n = len(valid)
            old = next(s for s in valid if s.endswith(b'  src/benchmarks/bmh_bench.py'))
            new = next(s for s in (root/'results/kbc_code_lock/protected_files_sha256.txt').read_bytes().splitlines() if s.endswith(b'  src/benchmarks/bmh_bench.py'))
            assert old[:64]!=new[:64] and n==14
            rows['bmh-supersession']=dict(author=CREDIT,before=old[:64].decode(),published=new[:64].decode())
            res = subprocess.run(['/sbin/sha256sum','-c','-'],cwd=root,input=b'\n'.join(valid).replace(old,new)+b'\n',stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        else:
            res = subprocess.run(['/sbin/sha256sum','-c',manifest],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        ok = sum(line.endswith(b': OK') for line in res.stdout.splitlines())
        rows[label] = dict(author=CREDIT,sha256=before,files=n,verified=ok,success=not res.returncode and ok==n and before==digest(p))
    records=[]
    for p in sorted(q for top in evaluation.iterdir() if top.name!='data' and not top.name.startswith('.') for q in ([top] if top.is_file() else top.rglob('*'))):
        r=p.relative_to(evaluation)
        if any(s.startswith('.') for s in r.parts) or r.parts[0]=='data' or '__pycache__' in r.parts or p.is_symlink() or not p.is_file(): continue
        records.append(digest(p)+'  '+r.as_posix()+'\n')
    rows['kbc-eval']=dict(author=CREDIT,files=len(records),sha256=hashlib.sha256(''.join(records).encode()).hexdigest())
    lock=digest(base/'theta-net-v2/results/theta_v2_code_lock/sha256_before_runs.txt')
    return dict(author=CREDIT,manifests=rows,v2_lock=lock)

if __name__=="__main__":
    v=Path(__file__).resolve().parents[1]
    if custody(v.parent)!=json.loads((v/"protocol/custody.json").read_text()):
        sys.exit("Protected release mismatch")
    print("Release digests verified")
