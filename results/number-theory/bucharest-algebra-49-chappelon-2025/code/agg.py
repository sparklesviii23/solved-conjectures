# Replay: python3 -I agg.py 47 8   (aggregate out_G_r.txt; check Conjectures 4.2, 4.3, 4.4 and leaf ratio)
import sys
G,NP=int(sys.argv[1]),int(sys.argv[2])
cnt={}; lv={}; lt={}
for r in range(NP):
    for line in open(f'out/out_{G}_{r}.txt'):
        a=line.split('|'); g=int(a[0].split()[1])
        c=list(map(int,a[1].split())); t=list(map(int,a[2].split()[1:]))
        cnt[g]=[x+y for x,y in zip(cnt.get(g,[0]*len(c)),c)]
        lt[g]=[x+y for x,y in zip(lt.get(g,[0]*len(t)),t)]
        lv[g]=lv.get(g,0)+int(a[0].split()[3])
known={30:5646773}
for g,v in known.items(): print('check n(%d)='%g,sum(cnt[g]),'expected',v)
bad42=[];bad43=[];bad44=[]
for g in range(1,G+1):
    seq=cnt[g][1:g+1]
    # unimodal
    i=0
    while i+1<len(seq) and seq[i]<=seq[i+1]: i+=1
    while i+1<len(seq) and seq[i]>=seq[i+1]: i+=1
    if i!=len(seq)-1: bad42.append(g)
    if g<G:
        for t in range(2,g+1):
            if not cnt[g][t]<cnt[g+1][t]: bad43.append((g,t,cnt[g][t],cnt[g+1][t]))
    if g>=2:
        q,r=divmod(g,4); b={0:2*q-1,1:2*q-1,2:2*q,3:2*q+1}[r]
        mt=max([t for t,x in enumerate(lt[g]) if x>0],default=0)
        if mt>b: bad44.append((g,mt,b))
print('Conj 4.2 unimodal failures g<=%d:'%G,bad42)
print('Conj 4.3 failures:',bad43)
print('Conj 4.4 failures:',bad44)
print('max leaf type vs bound (g, maxt, bound, #attaining):')
for g in range(34,G+1):
    q,r=divmod(g,4); b={0:2*q-1,1:2*q-1,2:2*q,3:2*q+1}[r]
    mt=max(t for t,x in enumerate(lt[g]) if x>0); print(g,mt,b,lt[g][mt])
print('n(g), l(g), l/n:')
for g in range(30,G+1): print(g,sum(cnt[g]),lv[g],round(lv[g]/sum(cnt[g]),6))
