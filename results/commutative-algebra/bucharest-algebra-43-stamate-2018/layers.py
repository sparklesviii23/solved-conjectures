import sys
sys.path.insert(0,'.')
from nsg import NS
a1,a2,a3,d=map(int,sys.argv[1:5])
from math import gcd
g=gcd(gcd(a1,a2),a3); B=[a1//g,a2//g,a3//g]
H=NS([a1,a2,a3,a1+d,a2+d,a3+d]); S=NS(B)
print('S',S.summary())
print('H type',H.t,'AS',H.AS(),'PF',H.PF)
LIM=H.F+3*H.m
Sset=set(x for x in range(0,LIM) if S.inH(x))
for r in range(g):
    ys=[y for y in range(-LIM//g, LIM//g) if H.inH(g*y+r*d)]
    y0=min(ys)
    Hr=set(y-y0 for y in ys if y-y0< LIM//g - 2*abs(y0))
    # compare with S
    top=max(Hr)
    diffS=[x for x in range(0,top) if (x in Hr)!=(x in Sset)]
    print('r',r,'min',y0,'Hr==S+min?',len(diffS)==0, 'first diffs',diffS[:8])
