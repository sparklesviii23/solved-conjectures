import sys
# decode cadical solution with var map -> orbit intervals "F G"
mp=[tuple(int(x,16) for x in l.split()) for l in open(sys.argv[1])]
val=set()
for l in open(sys.argv[2]):
    if l.startswith('v'):
        for x in l.split()[1:]:
            x=int(x)
            if 0<x<=len(mp): val.add(x)
out=open(sys.argv[3],'a')
for v in sorted(val):
    F,V=mp[v-1]; out.write('%x %x\n'%(F,F|V))
print('decoded',len(val))
