# domains.py : parameter domains of the families (as stated in answer.md) and a check that, among
# candidates with gcd 1, "in domain" <=> "4-generated, nearly Gorenstein, not almost symmetric".
import re, collections, sys
def inF1(a,b,al3,be3,al4,be4): return a>=2 and b>=2 and min(al3,be3)==1 and min(al4,be4)==1
def inF2(a,b,c,e,f): return min(a,b,c,e)>=1 and f>=2
def inT(A,B,C,P,Q,R):
    if not (A>=R>=2 and Q>=1 and C>=1 and P>=1 and B>=1): return False
    return (B==1 and P>=2) or (B==1 and P==1 and R>=3 and Q>=2) or (P==1 and R==2 and Q>=2 and C>=2)
def inU(A,L,M,N): return A>=2 and L>=1 and M>=1 and N>=2 and not (A==2 and L==1 and (M==1 or N==2))
def inV(a,b,c,d,e):
    if not (a>=2 and b>=2 and e>=2 and 0<=c<a and d>=0): return False
    if d==0 and c<2: return False
    if c==0 and d<2: return False
    if (a==2 or b==2) and e==2: return False
    if d==0 and b==2 and c==2: return False
    if c==0 and a==2 and d==2: return False
    return True
if __name__=='__main__':
    for fam,fn,keys,f in (('T','t02chk.txt','ABCPQR',inT),('U','uchk.txt','ALMN',inU),('V','vchk.txt','abcde',inV)):
        c=collections.Counter(); ngset=set(); domset=set()
        for l in open(fn):
            a,b=l.split('|'); d={k:int(v) for k,v in re.findall(r'(\w)=(\d+)',a)}
            tag=b.split()[2] if 'e=4' in b else b.split()[0]
            g=tuple(sorted(map(int,a.split()[:4])))
            if tag=='gcd>1': continue
            ind=f(*(d[k] for k in keys)); c[(ind,tag)]+=1
            if tag=='NG': ngset.add(g)
            if ind: domset.add(g)
        print(fam, dict(c), 'NG semigroups hit:',len(ngset),' by in-domain params:',len(domset), ' NG not reached in domain:', len(ngset-domset))
