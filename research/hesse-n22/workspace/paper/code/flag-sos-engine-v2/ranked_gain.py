"""Exact qutrit grouped curvature and ordered-switch Bernstein certificate."""
from fractions import Fraction as F
import json
from pathlib import Path
def constants():
    w=F(74377460209,112500000000)
    h=F(1,3)+F(9985,10**12)*(-40946496*2+70214677*F(8,9))
    return w,F('.0004'),3*(h-F('.0189')-F('.09')-F('.0004')),3*(F('.0189')+F('.09')/3)

def coeff(k,v,q,e,L,M=None):
    K=(2+v)/3;R=3/(1-v)-2
    slopes=[v*L[j] if j>=k else -(1+q)*v*(e-L[j]) for j in range(9)]
    bias=-e
    if k:
        bias+=(1+q)*K*(R-1)*(e-L[k-1])
    else:
        bias+=v*(1+1/q)*e
        slopes=[x+v*(1+q)*(e-l) for x,l in zip(slopes,L)]
    # At the minimum-trace label a, b_a=tr(P_a A_a)=0. Its previous
    # contribution was only nonzero at the all-low vertex (L_a need not vanish).
    if k==0:
        slopes[-1]=0
    # z_j=c_j*x_hj has total one, has z_h=c_h, and z_j<=c_j.
    # Use a vertex-dependent cap tau for the remaining mass. Under the
    # decreasing order of L, the positive parts have explicit linear forms.
    if k:
        factor=(1+q)*K*(R-1)
        old=e-L[k-1]
        last=k-1
        index=(None,None,None,None,None,None,1,3,5)[k]
    else:
        factor=v*(1+1/q)
        old=e
        last=7 # the minimum label has zero target cost
        index=6
    cap=0 if index is None else e-L[index]
    bias+=factor*(cap-old)
    slopes[0]+=factor*(e-L[0]-cap)
    for j in range(1,last+1):
        if index is None or j>index:
            slopes[j]+=factor*(e-L[j]-cap)
    if M is not None:
        # T_j=(1-v)*mean_s-v*(2-c_j)*s_j <= 0. Subtract sum M_j*T_j
        # from the ranked B-1, since both summands are then nonnegative at failure.
        for j,m in enumerate(M):
            sj=R if j<k else 1
            bias+=2*v*m*sj
            slopes[j]-=v*m*sj
        for j in range(9):
            slopes[j]-=(1-v)*(R if j<k else 1)*sum(M)/3
    return slopes,bias

def functions(k,v,q,e,L,M=None):
    w,u,A,B=constants();R=3/(1-v)-2
    slopes,bias=coeff(k,v,q,e,L,M)
    avgH=sum(slopes[:k])/k if k else 0
    avgL=sum(slopes[k:])/(9-k) if k<9 else 0
    varH=sum((x-avgH)**2 for x in slopes[:k])
    varL=sum((x-avgL)**2 for x in slopes[k:])
    def terms(z):
        p=z/k if k else 0;r=(1-z)/(9-k) if k<9 else 0
        s=1+(R-1)*z
        gain=(w-v+3*u*v*(z*p+(1-z)*r))*s+v*(R*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
        return gain-bias-3*(z*avgH+(1-z)*avgL)
    def loss(lo,hi):
        p=lo/k if k else 0;r=(1-hi)/(9-k) if k<9 else 0
        s=1+(R-1)*lo
        return 9/(4*v)*(varH/(R*(B+2*A*p)+3*u*s)+varL/(B+2*A*r+3*u*s))
    return terms,loss

def verify(v,q,e,L,M=None):
    assert 0<v<1 and q>0 and e>0 and len(L)==9 and e>=L[0] and L[-1]>=0
    assert all(l>=r for l,r in zip(L,L[1:]))
    assert M is None or (len(M)==9 and min(M)>=0)
    leaves=0; margin=F(1)
    for k in range(9): # s_min=1, including padded labels
        gain,loss=functions(k,v,q,e,L,M)
        a=max(F(0),1-F(9-k,3));b=min(F(1),F(k,3))
        stack=[(a,b,0)]
        while stack:
            x,y,n=stack.pop();h=(y-x)/3
            f0,f1,f2,f3=(gain(x+i*h) for i in range(4))
            # Values at thirds, converted to four cubic Bernstein controls.
            A=27*f1-8*f0-f3;B=27*f2-f0-8*f3
            low=min(f0,(2*A-B)/18,(2*B-A)/18,f3)-loss(x,y)
            if low>0:
                leaves+=1;margin=min(margin,low)
            else:
                assert n<52,(k,float(x),float(y),float(low))
                m=(x+y)/2
                stack.extend(((x,m,n+1),(m,y,n+1)))
    return leaves,margin
if __name__=='__main__':
    d=json.loads(Path(__file__).with_name('ranked_gain.json').read_text())
    n,m=verify(F(d['v']),F(d['q']),F(d['eps']),list(map(F,d['L'])),list(map(F,d.get('M',[0]*9))))
    print('[VERIFIED] ranked curvature bound',d['v'],n,'leaves; positive score gap >',float(m)*.99999)
