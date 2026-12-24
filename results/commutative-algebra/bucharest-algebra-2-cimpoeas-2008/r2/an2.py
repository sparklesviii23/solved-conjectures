import sys; sys.path.insert(0,'.')
from satfam import pc
from brkj import closers
r=17;w=8;j=1
rows=[]
for line in open('cert/hs_r17_d9_s1_bracket.txt'):
    F,G=[int(x,16) for x in line.split()]
    if pc(F)!=int(sys.argv[1]): continue
    U=((1<<r)-1)&~closers(F,r,j)&~F
    us=[i for i in range(r) if U>>i&1]; q=len(us)
    # arc structure: for each unmatched u_k, the Dyck word between u_{k-1} and u_k
    words=[]
    for k in range(q):
        a=us[k-1]; b=us[k]; wd=''
        p=(a+1)%r
        while p!=b:
            wd+='(' if F>>p&1 else ')'; p=(p+1)%r
        words.append(wd+('V' if G>>b&1 else 'u'))
    rots=[tuple(words[k:]+words[:k]) for k in range(q)]
    rows.append(' '.join(min(rots)))
for x in sorted(rows): print(x)
