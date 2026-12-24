import sys
from collections import Counter
best={}; cnt=Counter(); tot=0
for line in sys.stdin:
    if '|' not in line: continue
    p=line.split('|'); g=p[0].split(); m,F,gg,e,t=map(int,p[1].split()); ng='NG=1' in p[2]; as_='AS=1' in p[2]
    tot+=1
    for k,ok in (('ALL',True),('NG',ng),('AS',as_),('NGnotAS',ng and not as_)):
        if ok:
            cnt[(e,k)]+=1
            if t>best.get((e,k),(0,))[0]: best[(e,k)]=(t,line.strip())
print('total',tot)
for k in sorted(best): print(k,cnt[k],best[k])
