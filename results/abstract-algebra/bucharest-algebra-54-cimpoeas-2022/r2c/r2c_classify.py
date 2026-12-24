# Usage: python -I r2c_classify.py r2c_certs_direct.txt
# Parses certificate lines "C n i ... :: L == R" and sorts each relation into a family:
#   SIMPLEX(k):  (k-1)*S = sum_j (S - chi_j), S = chi_1+...+chi_k, chi_j distinct irreducibles
#   COMPANION:   (chi+a2) + a1 = (chi+a1) + a2, chi irreducible not in a1,a2, all four terms atoms
#   OTHER
import sys,re,collections
def parse_side(s):
    terms=[]
    for m in re.finditer(r'(?:(\d+)\*)?\[([^\]]*?) \|H\|=(\d+)\]',s):
        c=int(m.group(1) or 1); v=collections.Counter(); star=set()
        for t in m.group(2).split('+'):
            mm=re.match(r'(\d*)x(\d+)\((\d+)(\*?)\)',t)
            k=int(mm.group(1) or 1); j=int(mm.group(2)); v[j]+=k
            if mm.group(4): star.add(j)
        terms.append((c,v,star,int(m.group(3))))
    return terms
fam=collections.Counter(); ex={}
for line in open(sys.argv[1]):
    w=line.split(); gid=w[1]+'_'+w[2]
    lhs,rhs=line.split('::',1)[1].split(' == ')
    L=parse_side(lhs); R=parse_side(rhs)
    star=set().union(*[t[2] for t in L+R])
    f='OTHER'
    for A,B in ((L,R),(R,L)):
        if len(A)==1 and len(B)==A[0][0]+1 and all(c==1 for c,_,_,_ in B):
            S=A[0][1]; diffs=[S-b[1] for b in B]
            if all(sum(d.values())==1 and all((S-d)[k]==b[1][k] for k in set(S)|set(b[1])) for d,b in zip(diffs,B)):
                chis=[list(d)[0] for d in diffs]
                if len(set(chis))==len(chis) and collections.Counter(chis)==S:
                    f='SIMPLEX(%d)%s'%(len(chis),'-all-nonmonomial' if all(c in star for c in chis) else '')
        if len(A)==2 and len(B)==2 and all(t[0]==1 for t in A+B):
            for (a,b) in ((A[0][1],A[1][1]),(A[1][1],A[0][1])):
                for (c,d) in ((B[0][1],B[1][1]),(B[1][1],B[0][1])):
                    x=a-d
                    if sum(x.values())==1 and a==d+x and c==b+x:
                        j=list(x)[0]
                        if d[j]==0 and b[j]==0:
                            f='COMPANION(chi %s)'%('non-monomial' if j in star else 'monomial')
                            if not b or not d: f+=' trivial?'
    fam[f]+=1; ex.setdefault(f,[]).append(gid)
for f,c in fam.most_common(): print(c,f,'e.g.',' '.join(ex[f][:12]))
