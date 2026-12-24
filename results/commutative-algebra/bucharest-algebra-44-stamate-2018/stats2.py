import sys, re, collections
vals=collections.defaultdict(collections.Counter); n=0
for line in open(sys.argv[1]):
    g,rest=line.split('#',1); n+=1
    for part in rest.split(';'):
        name,b=part.strip().split('=',1)
        terms=re.findall(r'\(([^)]*)\)',b)
        for ti,t in enumerate(terms):
            for vi,v in enumerate(t.split(',')):
                vals[(name,ti)].update([(vi,int(v))])
print(n, end=': ')
out=[]
for name,ti in sorted(set((k[0],k[1]) for k in vals)):
    c=vals[(name,ti)]; s=[]
    for vi in range(4):
        vs=sorted(v for (i,v) in c if i==vi)
        if vs==[0]: s.append('0')
        elif len(vs)==1: s.append(str(vs[0]))
        else: s.append(f'{vs[0]}+')
    out.append((name,ti,'('+','.join(s)+')'))
d=collections.OrderedDict()
for name,ti,s in out: d.setdefault(name,[]).append(s)
print(' ; '.join(k+': '+' - '.join(v) for k,v in d.items()))
