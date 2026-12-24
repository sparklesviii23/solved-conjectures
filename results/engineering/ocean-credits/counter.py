"""The surface condition cannot be dropped: warm water that receives a little cold water in which project 1 is already in equilibrium.
Steady state of one warm surface box, high precision."""
from mpmath import mp, mpf, findroot, log, exp, sqrt, diff
import numpy as np
from chem import constants
mp.dps=40
def P(C,A,k):
    K0,K1,K2,KB,Kw,B=[mpf(float(z)) for z in k]
    f=lambda x:(lambda h:C*(K1*h+2*K1*K2)/(h*h+K1*h+K1*K2)+B*KB/(KB+h)+Kw/h-h-A)(exp(x)); x=findroot(f,(mpf(-19),mpf('-17.5')),solver='anderson',tol=1e-60); h=exp(x); return C*h*h/(h*h+K1*h+K1*K2)/K0
def eq(A,pa,k): return findroot(lambda c:(P(c,A,k)-pa)*1000,(mpf('.0019'),mpf('.0021')),solver='anderson',tol=1e-60)
if __name__=='__main__':
    cold,warm=constants(0,35),constants(28,35); A0,pa=mpf('.0023'),mpf('420e-6'); a=mpf('2e-5'); fr=mpf('.1')
    c0=eq(A0,pa,cold); c1=eq(A0+a,pa,cold); w0=eq(A0,pa,warm); r=(c1-c0)/a; print('cold water: C/A %.4f, project ratio C1/A1 %.4f; warm water: C/A %.4f'%(c0/A0,r,w0/A0))
    low=mpf(1)
    for tau in ('.02','.1','.5','2'):                             # residence time in the box divided by the gas exchange time (unit: C/pC)
        g=mpf(tau)*mpf('.4')                                      # C + g*(p-pa) = inflow
        def box(Cin,A): return findroot(lambda c:(c+g*(P(c,A,warm)-pa)-Cin)*1000,(mpf('.0019'),mpf('.0021')),solver='anderson',tol=1e-60)
        b=mpf('2e-5')                                             # project 2: fresh alkalinity in the warm box
        i0=fr*c0+(1-fr)*w0; i1=i0+fr*(c1-c0); C0,C1,C2,C12=box(i0,A0),box(i1,A0+fr*a),box(i0,A0+b),box(i1,A0+fr*a+b)
        W=(C1-C0)+(C2-C0)-(C12-C0); low=min(low,W); print('gas exchange %s: sum of separate - combined = %s mol/kg  (relative to project 1 effect %.1e)'%(tau,mp.nstr(W,5),W/(fr*a)))
    print('PASS' if low<-mpf('1e-11') else 'FAIL','counterexample: the sum of the separate runs is smaller than the combined run, smallest value %s mol/kg'%mp.nstr(low,5))
