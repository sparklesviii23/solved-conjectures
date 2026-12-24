import sys, collections
by=collections.defaultdict(list)
for line in open(sys.argv[1]):
    g,rest=line.split('#',1)
    key=' '.join(p.strip().split('=')[0] for p in rest.split(';'))
    by[key].append(line)
for i,(k,v) in enumerate(sorted(by.items(), key=lambda kv:-len(kv[1]))):
    open(f'fit_t3_{i}.txt','w').writelines(v); print(i,len(v),k)
