# Builds the n<=5 table of result.md from the solver logs (no solving here).
# sdepth = gamma if a verified partition with tops >= gamma exists (upper bound sdepth <= gamma is Cor. 2.6);
# sdepth = d < gamma if partition at d exists and both encodings report UNSAT at d+1.
import sys, ast; sys.path.insert(0,__file__.rsplit('/',1)[0])
from poset import *; import colon
def rd(f):
    r={}
    for l in open(f):
        a=l.split(' g ')[0]; n,E=a.split(' ',1); key=(int(n),E.strip()); w=l.split(); r[key]=(int(w[w.index('d')+1]),w[-2])
    return r
rows=[]
for n in (2,3,4,5):
    A=rd('logM_%d.txt'%n); Bl=rd('logB_%d.txt'%n)
    low=rd('logM_stars5_d6.txt') if n==5 else {}
    lowB=rd('logB_stars5_d6.txt') if n==5 else {}
    for key,(d,res) in A.items():
        E=[(u-1,v-1) for u,v in ast.literal_eval(key[1])]; ind=indsets(n,E); g=len(ind); al=max(pc(S) for S in ind)
        gm=gamma(n,g); b=colon.bound(n,E)[2][0]
        if res=='SAT': assert Bl[key][1]=='SAT'; sd=gm; ev='A,B SAT at gamma'
        else:
            assert Bl.get(key,(0,''))[1]=='UNSAT' and low[key][1]=='SAT' and lowB[key][1]=='SAT'
            sd=gm-1; ev='A,B UNSAT at gamma; A,B SAT at gamma-1'
        rows.append((n,key[1],g,al,2*n-al-1,gm,b,sd,ev))
print('| n | edges | g | alpha | depth | gamma | B(G) | sdepth | evidence |'); print('|'+'---|'*9)
for r in rows: print('| '+' | '.join(map(str,r))+(' **≠ gamma**' if r[7]!=r[5] else '')+' |')
