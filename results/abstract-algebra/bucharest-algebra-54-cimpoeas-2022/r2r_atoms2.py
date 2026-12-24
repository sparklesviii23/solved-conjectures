# r2r_atoms2.py FILE : for every core block in FILE (output of r2r_core2.g) compute the atoms of the
# block monoid, the rank, and one binomial relation between atoms (disjoint supports).
import sys
sys.setrecursionlimit(100000)
exec(open('r2r_atoms.py').read().split("for g in parse")[0])
def parse2(fn):
    out=[];cur=None;blk=None
    for line in open(fn):
        t=line.split()
        if t[0]=='G': cur={'id':(int(t[1]),int(t[2])),'name':' '.join(t[3:-1]),'blocks':[]}; out.append(cur)
        elif t[0]=='B':
            s=line[2:].strip(); i=s.index(']')
            blk={'degs':eval(s[:i+1]),'nonmon':eval(s[i+1:].strip().replace('true','True').replace('false','False')),'mons':[]}
            cur['blocks'].append(blk)
        elif t[0]=='M': blk['mons'].append(tuple(eval(line[2:])))
    return out
def fmt(side,degs,nm):
    return ' + '.join((str(c) if c>1 else '')+'['+','.join(('%s%d'%('*' if nm[i] else '',degs[i]) )+('^%d'%v[i] if v[i]>1 else '') for i in range(len(v)) if v[i])+']' for c,v in side)
bad=0;nb=0
for g in parse2(sys.argv[1]):
    seen=set()
    for b in g['blocks']:
        key=(tuple(b['degs']),tuple(sorted(b['mons'])))
        if key in seen: continue
        seen.add(key); nb+=1
        at=atoms_of(b['mons']); rk=rank(b['mons'])
        rel=relation(at) if len(at)>rk else None
        if rel is None: bad+=1
        print(g['id'],g['name'],'| degs',b['degs'],'rank',rk,'atoms',len(at),'|',
              (fmt(rel[0],b['degs'],b['nonmon'])+'  =  '+fmt(rel[1],b['degs'],b['nonmon'])) if rel else 'NO RELATION',
              '| raw', rel)
print('blocks',nb,'without relation',bad)
