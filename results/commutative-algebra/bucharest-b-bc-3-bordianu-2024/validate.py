# floor(q*(n)) from realcross must equal the exact hdepth data of B-BC-1 (n <= 3019).
import json,math,sys
from realcross import crossing,C0,C1
rows={}
for f in ('../B-BC-1/hd2000.jsonl','../B-BC-1/hd4000.jsonl'):
    for l in open(f): r=json.loads(l); rows[r['n']]=r
step=int(sys.argv[1]); lo=int(sys.argv[2])
bad=0;cnt=0
for mod in ('I','J','SI','SJ'):
    for n in range(lo,3020,step):
        q,kb,_,_=crossing(mod,n); cnt+=1
        if math.floor(q)!=rows[n]['h'+mod]: bad+=1; print('MISMATCH',mod,n,q,rows[n]['h'+mod])
print('checked',cnt,'mismatches',bad)
