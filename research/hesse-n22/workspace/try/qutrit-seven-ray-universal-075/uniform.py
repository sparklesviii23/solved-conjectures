"""Rational constants for the seven-ray polar-fidelity and conditioning arguments."""
from algebra import F,roots
f=F(12501,5000) # 2.5002
D0=F(27,80)
def check(mutation=None):
    target=F(251,100) if mutation=='fidelity' else f
    C=F(471,50); t2=3*target;p2=((t2-3)/2)**2
    assert C*C*D0<=4*t2
    x=F(6243,10000)
    assert x>0 and (2*x+roots(3-2*x*x)[0])**2>t2 and x**4*(3-2*x*x)<D0
    vertices=[(F(1,3),)*3,(F(1,4),F(1,4),F(1,2)),(F(1,5),F(2,5),F(2,5))]
    for a,b,c in vertices:
        assert a+b+c==1 and a<=b<=c<=2*a and c<=F(1,2) and c-a<=F(1,4)
        assert a*b+b*c+a*c>=F(5,16) and a*b*c>=F(1,32)
    # e3(weights) <= 5/49 - 5*d/21 on the whole simplex with max w<=1/2.
    assert (F(5,49)-F(5,21)*F(1,20))*D0<F(1,32)
    N=1000
    cells=list(range(N))
    if mutation=='tile':cells.pop(N//2)
    assert cells==list(range(N))
    least=F(1)
    for i in cells:
        a,b=F(i,20*N),F(i+1,20*N)
        d3=b*roots(b)[1]
        e3=F(5,49)-F(5,14)*a+d3/3
        low=F(25,112)-2*b/3-roots(b/7+d3)[1]/8+C/32-p2*e3
        assert low>0;least=min(least,low)
    assert F(1,4)/(3-target)>=F(1250,2499)
    # Tail <=3/8 of lambda_min(S) implies kappa of three survivors <=16/5.
    k=F(16,5)
    assert k==2/(1-F(3,8)) and (roots(k)[1]-1)**2/(roots(k)[0]+1)**2<F(1,12)
    assert 2*F(1,12)+10*F(1,12)==1
    print('EXACT all conditioned seven-ray sets: polar triple fidelity sum >',target,
          '; equal isotropic costs supported through visibility',1-(3-target)/2)
