import sys
from collections import Counter
h=Counter(); ex={}
for line in sys.stdin:
    if '|' not in line or 'NG=1' not in line: continue
    p=line.split('|'); m,F,gg,e,t=map(int,p[1].split()); a='AS=1' in p[2]
    h[(e,t,a)]+=1; ex.setdefault((e,t,a),line.strip())
for k in sorted(h): print(k,h[k],ex[k])
