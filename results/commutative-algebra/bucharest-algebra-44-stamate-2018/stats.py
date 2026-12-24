import sys, re, collections
vals=collections.defaultdict(collections.Counter); n=0
for line in open(sys.argv[1]):
    g,rest=line.split('#',1); n+=1
    for part in rest.split(';'):
        name,b=part.strip().split('=',1)
        terms=re.findall(r'\(([^)]*)\)',b)
        for ti,t in enumerate(terms):
            for vi,v in enumerate(t.split(',')):
                vals[(name,ti,vi)][int(v)]+=1
print(n,'semigroups')
for k in sorted(vals):
    c=vals[k]
    if set(c)=={0}: continue
    print(k, dict(sorted(c.items())[:8]), '...' if len(c)>8 else '')
