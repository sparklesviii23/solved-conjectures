import json,re,glob,collections
print("== full scans ==")
tot=collections.Counter()
for f in sorted(glob.glob('logs/full/*.txt')):
    t=open(f).read()
    s=re.search(r'SUMMARY.*',t)[0]
    d=dict(kv.split('=',1) for kv in s.split()[1:])
    sol=re.findall(r'SOLITON p=\d+ g=(\d+) root=\d+ comp_roots=(\d+) cells=(\d+) depth=(\d+) .* trunc=(\d+)',t)
    certified=[int(g) for g,r,c,dep,tr in sol if tr=='0' and r=='1']
    shapes=re.findall(r'SHAPE v=(\d+) count=(\d+) cells=\[(\d+),(\d+)\] depth=\[(\d+),(\d+)\]',t)
    nonuni=[v for v,c,a,b,x,y in shapes if a!=b or x!=y]
    print(f"p={d['p']:>2} thr={d['thr']} adj={d['adj']} comps={d['components']:>6} trunc={d['truncated']} zero_root={d['zero_root']} multi_root={d['multi_root']} west>=2:{d['west_rows_vp>']} S(p,g) certified g={certified} shape-nonuniform valuations={nonuni}")
    tot['multi']+=int(d['multi_root']); tot['zero']+=int(d['zero_root']); tot['comps']+=int(d['components'])
print(dict(tot))
print("== local certificates ==")
rows=sum((json.load(open(f)) for f in sorted(glob.glob('logs/local_*.json'))),[])
key=collections.defaultdict(list)
for r in rows: key[(r['p'],r['thr'],r['adj'])].append(r)
allok=True
for k in sorted(key):
    rr=key[k]; gs=sorted(r['g'] for r in rr if r['trunc']==0 and r['roots']==1)
    full=list(range(max(2,k[1]),251))
    ok= gs==full; allok&=ok
    print(k,'certified g range',gs[0],'..',gs[-1],'complete list' if ok else 'GAPS', 'max depth',max(r['depth'] for r in rr),'max W',max(r['W'] for r in rr))
print('ALL LOCAL CERTIFIED:',allok, 'records',len(rows))
