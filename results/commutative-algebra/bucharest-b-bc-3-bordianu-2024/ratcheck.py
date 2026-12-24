# The Krawczyk enclosures of c0 and theta contain no rational p/r with r <= 10^6.
from fractions import Fraction
from decimal import Decimal as D, getcontext
getcontext().prec=60
E={'c0 ideals':('0.784240817821717608645460823553078613435913318','0.784240817821717608645460823553078613436142907'),
   'c0 quotients':('0.438198676101709063907092748501613211606352395','0.438198676101709063907092748501613211606495888'),
   'theta ideals':('0.267642277984266212543074143188080037871110285','0.267642277984266212543074143188080037871644079'),
   'theta quotients':('0.115787955486914208586492744893932466970174353','0.115787955486914208586492744893932466975749055')}
for nm,(a,b) in E.items():
    A=Fraction(D(a)); B=Fraction(D(b)); bad=[]
    for r in range(1,10**6+1):
        p=(B.numerator*r)//B.denominator          # floor(B r)
        if Fraction(p,r)>=A: bad.append((p,r)); break
    print(nm,'rationals with denominator <= 10^6 in the enclosure:',bad)
