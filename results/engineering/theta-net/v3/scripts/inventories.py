# (c) 2026 Vlad-Andrei Pomirleanu
from custody import CREDIT, digest, Path, json, subprocess

def compare(root):
    p=root/'theta-net-v2'
    q=root/'omega-net'
    h=json.loads((root/'xi-net/results/start.json').read_text())
    assert len(h['omega2'])==487
    def check(folder,lines):
        proc=subprocess.run(['/sbin/sha256sum','-c','-'],cwd=folder,input=lines,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if proc.returncode or sum(row.endswith(b': OK') for row in proc.stdout.splitlines()) != len(lines.splitlines()):
            raise ValueError('Inventory mismatch')
        return len(lines.splitlines())
    answers={}
    files=[('gauge',root.parent/'math'/'gauge-multipole-tensor',q/'protocol/protected.sha256')]
    for name,prefix in [('xi-net','xi'),('sigma-net','sigma'),('theta-net','theta'),('theta-net-v2','theta_v2')]:
        files.append((name,root/name,root/name/f'results/{prefix}_code_lock/sha256_before_runs.txt'))
    for name,folder,file in files:
        answers[name]=dict(author=CREDIT,files=check(folder,file.read_bytes()),sha256=digest(file))
    answers['omega2']=check(root/'omega2-net',''.join(f'{v}  {k}\n' for k,v in sorted(h['omega2'].items())).encode())
    data=json.loads((p/'protocol/inputs.json').read_text())['archives']
    assert all(data[k]==h[k] for k in ('A','D','R1','R2'))
    answers['archives']=data
    answers['author']=CREDIT
    return answers

if __name__=="__main__":
    v=Path(__file__).resolve().parents[1]
    result=compare(v.parent)
    if result!=json.loads((v/"protocol/inventories.json").read_text()):
        raise ValueError("Historical reference")
    print("Protected inventories verified")

