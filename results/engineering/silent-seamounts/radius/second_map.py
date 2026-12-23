"""Second implementation of the map F of RADIUS.md (sections 2 to 4) in floating point, written separately from check_radius.py.  Used by check_parts.py."""
import numpy as np
def AB(e,y):
    O=np.sqrt(1+e*y); 
    A=(y+e*y*y/2)/O; B=(O**3+3/O)/4; dA=(3*O+O**-3)/4; dB=3*e*(O-O**-3)/8
    return A,B,dA,dB
def intAB(e,y):     # int_0^y of A,B,tA,tB by Gauss-Legendre
    x,w=np.polynomial.legendre.leggauss(12); T=y[...,None]*(x+1)/2; W=y[...,None]*w/2; A,B,_,_=AB(e,T)
    return [(W*f).sum(-1) for f in (A,B,T*A,T*B)]
def cumint(f,df,h):   # int_0^{mid} and total of piecewise linear f+df*(y-ymid) on subcells
    L=np.cumsum(f)*h-f*h/2-df*h*h/8; return L,f.sum()*h
def calF(e,m,F2,y,h,s,d,ee,g,f,q,dl,er,kern=None):
    """rates at sub-midpoints y with slopes dl (dict); er: dict of 12 remainders 'w-a' etc (arrays or 0) ; returns new rates and new q"""
    A,B,dA,dB=AB(e,y); A2,B2=[x[0] for x in AB(e,np.array([2.]))[:2]]
    Is,I2=cumint(s,dl['s'],h); If=f.sum()*h; Ld,Td=cumint(d,dl['d0'],h); Le,Te=cumint(ee,dl['ds'],h); Lg,Tg=cumint(g,dl['dg'],h)
    V=A2/(np.exp(1+I2)-1-(B2-1)); P1=(2-If)/(A2+(B2-1)*V); P0=P1*V; a1=P0*B+P1*A; a0=a1*(np.log(a1/P0)-1+P0/a1-Is)
    s0=-(Td-Ld); sm=-Ld-(Te-Le); g0=Lg; Q0=Tg; Q1=P0*P1+q; g1=Q0*B+Q1*A; da1=P0*dB+P1*dA; dg1=Q0*dB+Q1*dA; dm=ee-d
    IA,IB,IyA,IyB=intAB(e,y)
    def mom(G,k0,k1):
        c=G*d; J=np.cumsum(c)*h-c*h/2; T=c.sum()*h; c2=c*s0; K=np.cumsum(c2)*h-c2*h/2; U=c2.sum()*h
        return J,K,T-J+k0*IB+k1*IA,U-K+k0*IyB+k1*IyA,T,U
    Ma=mom(a0,P0,P1); Mg=mom(g0,Q0,Q1); k0=3/16*e*e
    def part(p,q_,Gp,Gq,I,M1,tag,fld):
        x=(p+q_)/2; l=q_-p; op,ox,oq=1+e*p,1+e*x,1+e*q_; u=(e*l/2/ox)**2; M=M1-x*I
        wp=k0/(op*ox)*(l*Gp+I-e/2*(1/op+1/ox)*M)+er.get('p'+tag+fld,0)
        mq=k0/(oq*ox)*(l*Gq+I-e/2*(1/oq+1/ox)*M)+er.get('q'+tag+fld,0)
        w=-k0*l*((1+u/2)/ox**2*I-e/(op*ox*oq)*M)+er.get('w'+tag+fld,0)
        return Gp+Gq+w,wp,mq
    def EP(p,q_,al,ga):
        W=np.sqrt(1+e*(p+q_)/2); E=W+e*m/W**2*(al/2+e*F2*m*ga); n=(al+e*m*ga/2)/W**2; return E,n/E
    am,pam,qam=part(sm,s0,0*y,a0,Ma[0],Ma[1],'m','a'); gm,pgm,qgm=part(sm,s0,0*y,g0,Mg[0],Mg[1],'m','g')
    az,pa0,qa0=part(s0,y,a0,a1,Ma[2],Ma[3],'0','a'); gz,pg0,qg0=part(s0,y,g0,g1,Mg[2],Mg[3],'0','g')
    Em,pm_=EP(sm,s0,am,gm); E0,p0=EP(s0,y,az,gz)
    kma=dm*pam+d*qam; kmg=dm*pgm+d*qgm; k0a=d*pa0+qa0; k0g=d*pg0+qg0
    rm=pm_-a0; r0=p0-a0-a1; DD=p0-pm_; Sig=pm_*kma+p0*k0a-kmg-k0g
    da=(p0*da1-dg1-Sig)/DD; dn=1+2*m/E0*(da-da1+k0a); dmn=dn+2*m/Em*(kma-da); gn=dg1+p0*(da-da1+k0a)-k0g
    sn=(da1*(r0*(a0-P0)-rm*(a0+a1-P0))+a1*(dg1-P0*da1+Sig))/(a1**2*DD); fn=da*(1/Em-1)+(da1-da)*(1/E0-1)-k0a/E0-kma/Em
    # q at y=0 : part 0 is (p,q)=(sigma0(0),0)
    z=np.zeros(1); p=np.array([-Td])
    e0={k:(v[:1] if np.ndim(v) else v) for k,v in er.items()}; er_=er; 
    def part0(I,M1,Gq,fld):
        x=p/2; l=-p; op,ox,oq=1+e*p,1+e*x,1.; u=(e*l/2/ox)**2; M=M1-x*I
        wp=k0/(op*ox)*(I-e/2*(1/op+1/ox)*M)+e0.get('p0'+fld,0); mq=k0/(oq*ox)*(l*Gq+I-e/2*(1/oq+1/ox)*M)+e0.get('q0'+fld,0); w=-k0*l*((1+u/2)/ox**2*I-e/(op*ox*oq)*M)+e0.get('w0'+fld,0); return Gq+w,wp,mq
    aa,wpa,qa=part0(Ma[4],Ma[5],P0,'a'); gg,wpg,qg=part0(Mg[4],Mg[5],Q0,'g'); E,ps=EP(p,z,aa,gg)
    d00=(1+2*m/E*(-P1+qa))/(1-2*m/E*wpa); qn=((ps-P0)*P1-ps*(d00*wpa+qa)+(d00*wpg+qg))[0]
    return dict(s=sn,d0=dn,ds=dn+dmn,dg=gn,f=fn),qn,dict(a0=a0,g0=g0,s0=s0,sm=sm,P0=P0,P1=P1,Q0=Q0,Q1=Q1,Td=Td,Te=Te,E0=E0,Em=Em,D=DD,wa=(am-a0,az-a0-a1))
