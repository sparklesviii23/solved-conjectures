"""PSD and balance checks against a physical frame at zero shift."""
from program import *
from check2 import example,evaluator
assert al==0 and not os.getenv('BIAS')
def check(*args):
    C,B,s,keys,sc,tr,ids=sdp.wt.assemble(blocks(*args))
    y=evaluator(*example())
    val=np.array([y(*w) for w in ids])
    eq=val@C
    print(len(s),'blocks',len(ids),'terms',C.shape[1],'signed')
    print("zero discrepancy",np.max(abs(eq[:-1]),initial=0),"target",eq[-1])
    assert abs(eq[-1]-1)<1.e-10 and np.max(abs(eq[:-1]),initial=0)<1.e-7
    z=(val*np.array([w[0]==0 for w in ids])@B)*sc
    order=[]
    a0=0
    for name,n in zip(keys,s):
        l=n*(n+1)//2
        k,h=np.tril_indices(n)
        M=np.zeros((n,n));M[k,h]=M[h,k]=z[a0:a0+l]
        a0+=l
        order.append((np.linalg.eigvalsh(M)[0],str(name)))
    print("minimum",min(order),"negative blocks",sum(x<-1.e-7 for x,n in order))
    if min(order)[0]<-1.e-7:print(sorted(order)[:7])
    assert min(order)[0]>-1.e-7
    print("PASS")
if __name__=="__main__":check(*map(int,sys.argv[1:]))
