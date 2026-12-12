"""Independent direct triple contraction of the parameter-shift identity."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit2 as au
from region import *
def verify(data,k):
    obj=Change(data)
    V,W,B,S=au.frame(k);C=list(zip(B,S));a=W[0];T=au.dot(W,S)
    z=[F(b,data['scale']) for b in data['z']]
    o,m=operators2(obj.A,obj.B,obj.d,obj.h,z,len(obj.U),1)
    def val(i,j,l):return au.evaluate(V,C,o[1],(i,j,l))
    ord1=sum(W[i]*W[j]*W[l]*val(i,j,l) for i,j,l in au.combinations(range(1,9),3))
    total=0;rows=0;anc=0;cor=0
    for i,j in au.combinations(range(1,9),2):
        u=9*W[i];y=9*W[j]
        for (f,g),P in m.items():
            total+=u**f*y**g*au.evaluate(V,C,P[1],(i,j,0))
            if f!=g:total+=u**g*y**f*au.evaluate(V,C,P[1],(j,i,0))
        anc+=W[i]*W[j]*val(i,j,0)
        x=au.dot(V[i],V[j])**2
        cor+=2*W[i]*W[j]*sum(t*(2*x-1)**(n+2) for n,t in enumerate(obj.U))
    for i in range(1,9):
        x=au.dot(V[i],V[0])**2
        y=au.dot(B[i],V[0])**2
        z=au.dot(B[0],V[i])**2
        rows+=W[i]*obj.H(a,T,W[i],S[i],x,y,z)
    dif=total+81*ord1-obj.C(a,T)-81*(rows+(obj.A-a)*anc+(T-obj.T)*cor)
    print(k,'rays',a,T,'transport discrepancy',dif,flush=True)
    assert dif==0
if __name__=='__main__':
    data=load(sys.argv[1])
    verify(data,6);verify(data,9)
