"""Exclude strict intersection of three planar disks with outward integer bounds."""
from math import isqrt
import sys
assert __debug__
def up(a,b):
    return -((-a)//b)
def cap(x0,x1,y0,y1):
    if x0>y1:return C*(x0-y1)**2//(4*x0*y1)
    if y0>x1:return C*(y0-x1)**2//(4*y0*x1)
    return 0
def against(L,H):
    a,b,u,v=L
    A,B,U,V=H
    if a>B or b>7*S//10:return 0
    k=isqrt((S*S-a*a)*(S*S-b*b))
    D=up(k+1-a*b,S)
    if b>D:return 0
    d=(isqrt((S*S-A*A)*(S*S-B*B))-A*B)//S
    lo=[a,max(b,a),max(b,d)]
    hi=[min(A,B),min(B,D),D]
    if min(hi)<0 or any(i>j for i,j in zip(lo,hi)):return 0
    x=[S,u,v];y=[S,U,V]
    rad=[];cen=[]
    for i in range(3):
        j=i-1;k=i-2
        w=S*S-hi[i]*hi[i]+cap(x[j],y[j],x[k],y[k])
        rem=lam*S-p*isqrt(w)
        if rem<=0:return 1
        rad.append(up(2*S*rem,q*(x[j]+x[k])))
        cen.append((2*S*lo[i])//(y[j]+y[k]))
    M=[]
    for i in range(3):
        j=i-1;k=i-2
        D=cen[j]**2+cen[k]**2+2*cen[j]*cen[k]*lo[i]//S
        if D>=(rad[j]+rad[k])**2:return 2
        M.append(rad[j]**2+rad[k]**2-D)
    a,b,c=M
    r,s,t=rad
    # positive diagonal 2r^2, 2s^2, 2t^2. The off-diagonals are c,b,a.
    if 2*r*s*t+a*r+b*s+c*t<=0:
        if 4*(r*s*t)**2+a*b*c<=(a*r)**2+(b*s)**2+(c*t)**2:return 3
    return -1
def run(bits,Q,V):
    global S,C,lam,p,q
    S=1<<bits
    # q and lam are in millionths. Keep p in the same units with a dyadic denominator.
    q=Q*S;lam=V*S
    p=isqrt(1000000000000*S*S-q*q)
    C=(1000000000000-V*V)*S*S//1000000000000
    assert 0<q<lam<p
    assert 16*p*p*21//25>16*lam*lam
    assert C*49*p*p>32*(lam*lam*S*S-p*p*((S*S*21)//40))
    N=[0]*4
    top=0
    pending=[([S*4//10,S*4//10,S//8,S//8],[up(S,2),up(S*7,10),8*S,8*S],0)]
    while pending:
        L,H,h=pending.pop()
        j=against(L,H)
        if j>=0:N[j]+=1;top=max(top,h);continue
        sizes=[32*(H[i]-L[i]) for i in (0,1)]+[(H[i]-L[i])*2*S//(H[i]+L[i]) for i in (2,3)]
        i=sizes.index(max(sizes))
        m=(L[i]+H[i])//2
        if m==L[i]:raise ArithmeticError((L,H))
        L1=L.copy();L1[i]=m
        H0=H.copy();H0[i]=m
        pending.append((L1,H,h+1))
        pending.append((L,H0,h+1))
    print("q",Q,"lambda",V,"bits",bits,"leaves",sum(N),"maximum depth",top,"by test",N,flush=True)
if __name__=="__main__":
    run(*map(int,sys.argv[1:]))
