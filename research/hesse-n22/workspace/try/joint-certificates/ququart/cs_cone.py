"""Integer contraction check with room for the exact endpoint marginal correction."""
from fractions import Fraction
V=Fraction(782331,1000000)
E=(1-V)/2
EE=4*E**2
KK=4*V

def pass_table(data):
    for i in range(0,len(data),7):
        w=data[i]-250
        if w<=0: return False
        u,v=data[i+1:i+4],data[i+4:i+7]
        p=[x+y for x,y in zip(u,v)]
        m=[x-y for x,y in zip(u,v)]
        a=EE.numerator*w*w-EE.denominator*sum(x*x for x in p)
        b=KK.numerator*w*w-KK.denominator*sum(y*y for y in m)
        if a<=0 or b<=0:return False
        c=sum(x*y for x,y in zip(p,m))
        if a*b<=EE.denominator*KK.denominator*c*c:return False
    return True
