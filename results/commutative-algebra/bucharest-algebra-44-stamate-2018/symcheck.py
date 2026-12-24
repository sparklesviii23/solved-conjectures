# symcheck.py : symbolic identities used in answer.md (families F1, F2, T, U, V):
# binomials are homogeneous for the stated generators; staircase counts equal n1;
# Apery-difference identities; almost-symmetry discriminants.
import sympy as sp
def hom(n, binoms):
    for name,(u,v) in binoms.items():
        d=sp.expand(sum(ui*ni for ui,ni in zip(u,n))-sum(vi*ni for vi,ni in zip(v,n)))
        assert d==0, (name,d)
# F1
a,b,al3,be3,al4,be4,al1,be2=sp.symbols('a b alpha3 beta3 alpha4 beta4 alpha1 beta2',positive=True)
gp=al3*al4+al3*be4+be3*be4
n=(b*gp,a*gp,b*al1*al4+a*be2*(al4+be4),b*al1*(al3+be3)+a*be2*be3)
hom(n,{'q':((a,0,0,0),(0,b,0,0)),'m12':((al1,0,be3,0),(0,0,0,al4+be4)),'m13':((al1,be2,0,0),(0,0,al3,be4)),'m23':((0,be2,0,al4),(0,0,al3+be3,0))})
assert sp.expand(b*((al3+be3)*(al4+be4)-be3*al4)-n[0])==0
print('F1 ok')
# F2
a,b,c,e,f=sp.symbols('a b c e f',positive=True)
n=(b*(e+f+1)+c*(f+1)+f,(a+1)*(e+1)+f,f*((a+1)*(c+1)+a*b)+c*(a+1),(e+1)*(1+a+a*b+a*c)+c*e)
hom(n,{'B1':((a+1,0,0,0),(0,b,1,0)),'B2':((a,c+1,0,0),(0,0,1,1)),'B3':((a,1,e,0),(0,0,0,f+1)),'B4':((1,0,0,1),(0,b+c+1,0,0)),'B5':((0,c,0,f),(0,0,e+1,0))})
assert sp.expand(b*e+(b+c+1)*(f+1)-1-n[0])==0
w1=(b+c-1)*n[1]+f*n[3]; w2=(b+c)*n[1]+(f-1)*n[3]
print('F2 ok; 2w2-w1-n1 =',sp.factor(sp.expand(2*w2-w1-n[0])),'; 2w1-w2-n1 =',sp.expand(2*w1-w2-n[0]))
# T
A,B,C,P,Q,R=sp.symbols('A B C P Q R',positive=True)
n=(B*(C+Q)+P*(Q+1),A*P*(Q+1)+B*(Q*(R-1)-1),A*(C+Q)-Q*(R-1)+1,A*P*(C-1)+B*C*(R-1)+B+P*R)
hom(n,{'h1':((A,0,0,0),(0,1,B,0)),'h2':((1,C,0,0),(0,0,P,Q)),'h3':((R,C-1,0,0),(0,0,0,Q+1)),'h4':((R-1,0,P,0),(0,1,0,1)),'h5':((R-2,0,2*P,Q-1),(0,C+1,0,0)),'h6':((A-R+1,0,0,1),(0,0,P+B,0))})
assert sp.expand(C*B+(P+B)*Q+P-n[0])==0
n1,n2,n3,n4=n
w1=C*n2+(B-1)*n3; w2=(P+B-1)*n3+(Q-1)*n4; w3=(P-1)*n3+Q*n4
assert sp.expand(w1-w2-(n4-n1))==0 and sp.expand(w1-w3-(B*n3-n1))==0
E1=sp.expand(w2+w3-w1-n1); E2=sp.expand(w1+w3-w2-n1); E3=sp.expand(w1+w2-w3-n1)
assert sp.expand(E1-((P-1)*n3+(Q-1)*n4))==0
assert sp.expand(E2-((P-1)*n3+(R-2)*n1+(C-1)*n2))==0
assert sp.expand(E3-((A-R-1)*n1+Q*n4+(B-1)*n3))==0
E3b=sp.expand(E3.subs({B:1,R:A}))
assert sp.expand(E3b-(C*Q*(A*P+A-1)-C-P*(Q+1)))==0
E3c=sp.expand(E3.subs({A:2,R:2,P:1}))
print('T ok; E3(A=R=2,P=1) =',E3c)
# U
A,L,M,N=sp.symbols('A L M N',positive=True)
n=(L*N+M+N-1,A*(M+1)+N-2,A*N*(L+1)-2*A-N+2,A*(L+1)*(M+1)-2*L-M-1)
hom(n,{'u1':((A,0,0,0),(0,1,1,0)),'u2':((A-1,L,0,0),(0,0,1,1)),'u3':((A-2,1,M,0),(0,0,0,N)),'u4':((1,L-1,0,N-1),(0,0,M+1,0)),'u5':((A-1,0,M,0),(0,L,0,N-1)),'u6':((1,0,0,1),(0,L+1,0,0))})
assert sp.expand((L+1)*N-1+M-n[0])==0
n1,n2,n3,n4=n
W1=M*n3; W2=L*n2+(N-2)*n4; W3=(L-1)*n2+(N-1)*n4
assert sp.expand(W2-W3-(n2-n4))==0 and sp.expand(W1-W2-(n4-(A-1)*n1))==0 and sp.expand(W1-W3-(n2-(A-1)*n1))==0
E1=sp.expand(W2+W3-W1-n1); E2=sp.expand(W1+W3-W2-n1); E3=sp.expand(W1+W2-W3-n1)
assert sp.expand(E1-((A-2)*n1+(L-1)*n2+(N-2)*n4))==0
assert sp.expand(E3-(M*n3-L*n2))==0
a_,l_,m_,n_=sp.symbols('a_ l_ m_ n_',nonnegative=True)
E2s=sp.Poly(sp.expand(E2.subs({A:a_+2,L:l_+1,M:m_+1,N:n_+2})),a_,l_,m_,n_)
print('U ok; E2 with A=2+a_,L=1+l_,M=1+m_,N=2+n_ : coefficients',sorted(set(E2s.coeffs())))
# V
a,b,c,d,e=sp.symbols('a b c d e',positive=True)
n3=a*d+b*c; n=(b*e,a*e,n3,(e-1)*n3+e*(a*b-a-b))
hom(n,{'p':((a,0,0,0),(0,b,0,0)),'r':((c,d,0,0),(0,0,e,0))})
print('V ok')
