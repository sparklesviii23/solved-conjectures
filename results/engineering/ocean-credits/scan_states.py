"""Dense grid of surface states: smallest [CO3]/c* and smallest m - eta (PROOF.md, end of section 2)."""
from chem import *
b=[9,9]
for T in np.linspace(-1.8,35,24):
    for S in np.linspace(25,42,8):
        k=constants(T,S); K0,K1,K2,KB,Kw,B=k; h,A=np.meshgrid(np.logspace(-9.6,-6.3,3000),np.linspace(1.6e-3,2.8e-3,9)); s=state(h,A,k); z=(s['p']>50e-6)&(s['p']<2000e-6)&(s['C']>0)
        c=s['p']*K0*K1*K2/h**2; cs=B*KB*(KB*h+3*KB*K2+h*K2)/(KB+h)**3+Kw*K2/h**2+h+3*K2; b=[min(b[0],(c/cs)[z].min()),min(b[1],(s['mminus']-s['eta'])[z].min())]
print('dense grid: min [CO3]/c* %.3f, min m-eta %.4f'%tuple(b))
