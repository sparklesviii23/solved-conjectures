import subprocess, re, os, sys
S='/private/tmp/claude-501/s/255504328223/scratchpad/qutrit1925'
REPO='/Users/vii/Projects/harness/proof-harness/n22-formalization'
P='research/hesse-n22/workspace/try'
files=open(S+'/pyfiles.txt').read().split()
env=dict(os.environ)
todo=['qutrit-four-kernels']; done=set(); missing=[]
while todo:
    d=todo.pop()
    if d in done: continue
    done.add(d)
    os.makedirs(f'{S}/deps/{d}',exist_ok=True)
    for f in files:
        if f.startswith(f'{P}/{d}/') and f.count('/')==P.count('/')+2:
            r=subprocess.run(['git','-C',REPO,'show',f'a8257b9:{f}'],capture_output=True,env=env)
            if r.returncode: missing.append(f); continue
            open(f'{S}/deps/{d}/'+os.path.basename(f),'wb').write(r.stdout)
            for n in set(re.findall(rb'qutrit-[a-z0-9-]+',r.stdout)):
                n=n.decode()
                if n not in done: todo.append(n)
print(sorted(done)); print('missing',missing)
