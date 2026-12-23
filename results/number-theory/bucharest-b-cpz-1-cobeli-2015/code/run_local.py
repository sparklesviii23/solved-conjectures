"""Certify S(p,g) for large g by exact local computation (zscan local).
For each (p,g,thr,adj): double the half-window W (W < p^g) until the soliton component of the
root is complete (no cell adjacent to the outside of the exact region).  Records shape data."""
import subprocess, sys, re, json
P=[int(x) for x in sys.argv[1].split(",")]; GMAX=int(sys.argv[2]); out=sys.argv[3]; GMIN=int(sys.argv[4]) if len(sys.argv)>4 else 2
rows=[]
for p in P:
  for thr in (2,3):
    for adj in (0,1):
      for g in range(max(2,thr,GMIN),GMAX+1):
        W=32; res=None
        while True:
          if W>=p**g: W=p**g-1
          o=subprocess.run(['./zscan','local',str(p),str(g),str(W),str(thr),str(adj)],capture_output=True,text=True).stdout
          m=re.search(r'SOLITON p=(\d+) g=(\d+) root=\S+ comp_roots=(\d+) cells=(\d+) depth=(\d+) cols=\[root-(\d+), root\+(\d+)\] maxval=(\d+) trunc=(\d+)',o)
          s=re.search(r'multi_root=(\d+)',o)
          res=dict(p=p,g=g,thr=thr,adj=adj,W=W,roots=int(m[3]),cells=int(m[4]),depth=int(m[5]),left=int(m[6]),right=int(m[7]),trunc=int(m[9]),window_multi_root=int(s[1]))
          if res['trunc']==0 or W>=p**g-1 or W>=1<<15: break
          W*=2
        rows.append(res)
        print(json.dumps(res),flush=True)
json.dump(rows,open(out,'w'))
