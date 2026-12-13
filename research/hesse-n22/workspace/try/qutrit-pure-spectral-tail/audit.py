"""Second check in eigenvalue coordinates b,c using squared comparisons."""
from fractions import Fraction as Q
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify_tail
if not __debug__:raise RuntimeError('Assertions required')
def audit(U,eta):
    h=Q(1,2)
    B=h-verify_tail.root((h-(1-(1-U)*(verify_tail.root(h)+verify_tail.root(Q(405,1000))+verify_tail.root(Q(95,1000)))**2/3)**2/2)/2)
    def g(b,c):return 2*((h-b)**2-c*(1-b-c))
    def ok(p,q,l,r):
        r=min(r,q)
        if r<l or 2*p+l>1:return True
        # The function g is the purity minus 1/2, decreasing in both
        # coordinates on the ordered triangle. Use its convex tangent below.
        v=g(p,l)
        if v<0:return True
        u=max(Q(0),v-2*(1-2*p-l)*(q-p)-2*(1-p-2*l)*(r-l))
        if (h+3*u)*u>3*eta*(h+v-p)*(h+v-l):return True
        a=max(p,1-q-r)
        if not p*l:return False
        k=Q(27,2)+3*u/((1-p-l)*q*r)
        gap=9*U*U/4-Q(7,4)+7*v/2+(1+6*v)/(8*k)
        return gap<0 or 12*(1-U)*6*a*p*l*64/42>gap**2
    pairs=[(Q(0),B,Q(0),B)]
    n=0
    while pairs:
        p,q,l,r=pairs.pop()
        n+=1
        if ok(p,q,l,r):continue
        assert n<100000 and q-p>Q(1,10**9)
        x=(p+q)/2;y=(l+r)/2
        pairs.extend((a,b,c,d) for a,b in [(p,x),(x,q)] for c,d in [(l,y),(y,r)])
    print("PASS",U,eta,n)
if __name__=="__main__":
    for u,n in [(935,10),(930,20),(920,40),(910,60),(900,75),(890,85),(880,100),(870,110),(860,120),(850,125),(840,135),(830,140),(820,150),(810,155),(800,160)]:
        audit(Q(u,1000),Q(n,1000))
    audit(Q(798,1000),Q(1,6))
