from pathlib import Path
import table as t, audit as A, random,subprocess
rng=random.Random(2437164)
D=Path(__file__).parent
rows=[];ex=[];non=0;hi=0
while len(rows)<144:
    m=rng.choice([2,2,3]);ids=rng.choices(range(len(t.order)),k=m)
    branches=[t.order[i] for i in ids];n=sum(map(t.nedge,branches))
    if n>7 or n<3:continue
    status=rng.randrange(4)
    E,S,R,sv=A.raw(t.node(status,branches));v=sv(R,tuple(S))
    non+=v!=n%2;hi+=v>1
    rows.append(' '.join(map(str,[len(rows),status,m,*[i+1 for i in ids]])));ex.append(v)
proc=subprocess.run([str((D/'star').resolve()),'states'],input='\n'.join(rows)+'\n',text=True,stdout=subprocess.PIPE,check=True,cwd=D)
got=[int(line.split()[1]) for line in proc.stdout.splitlines()]
assert got==ex and non>=30 and hi>=30,(got,ex,non,hi)
print('Independent raw full-position checks:',len(ex),'partially marked states,',non,'nonparity,',hi,'SG>1; maximum SG',max(got))
