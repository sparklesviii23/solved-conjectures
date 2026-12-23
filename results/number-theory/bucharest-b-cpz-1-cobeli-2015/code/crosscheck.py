"""Cross-check zscan (C) against the independent numpy/scipy implementation local.py."""
import subprocess,re
from local import solve
bad=0;n=0
for p in (5,7,13,17,31):
  for g in range(2,9):
    for adj,st in ((0,'HEX'),(1,'SQ8')):
      import local
      s=solve(p,g,2,local.HEX if adj==0 else local.SQ8,W0=16,Wmax=4096)
      o=subprocess.run(['./zscan','local',str(p),str(g),str(s['W']),'2',str(adj)],capture_output=True,text=True).stdout
      m=re.search(r'cells=(\d+) depth=(\d+) cols=\[root-(\d+), root\+(\d+)\].*trunc=(\d+)',o)
      ok=(int(m[1]),int(m[2]),int(m[3]),int(m[5])==0)==(s['cells'],s['depth'],s['left'],s['complete']); n+=1; bad+= not ok
      if not ok: print('MISMATCH',p,g,adj,s['cells'],s['depth'],m.groups())
print('crosscheck cases',n,'mismatches',bad)
