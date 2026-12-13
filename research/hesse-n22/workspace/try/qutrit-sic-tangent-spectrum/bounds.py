"""Directed dyadic checks on all constants in Result.md."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import rough
from boxes import *
if not __debug__:raise ValueError('Run without -O')
def q(a,b=100):
    return B(a)/b
def cap(a,b):
    less(a,b,"strict upper bound")
def log(title,*xs):
    print(title,"upper ceilings in billionths",*(-(-x.h*10**9//S) for x in xs))
h=rough.eps
assert h.l*25000<=S<=h.h*25000
f=q(901)
g=q(902)
cap(9/(1-12*h),f)
cap(f/root(2),q(640))
cap(12*root(q(75)+f*h),q(1040))
cap(q(1040)/root(2),f)
cap(q(9997,10000),root(q(25)-q(640)*h)+q(50))
cap(f/q(9997,10000),g)
cap(2*g/root(2),q(1276))
cap(4*f/root(2),q(2549))
M=1+q(1280)*h
P=root((4*q(1040)).sq()+q(1276).sq()*(4+14*M.sq()))
Q=16*f+q(2549)*root(4+14*M.sq().sq())
Z=2*(3*16*f+q(1276)*M.sq()*M*root(3*16**2+18*4**2))
cap(P,71)
cap(Q,255)
cap(Z,1720)
log('moments/h',P,Q,Z)
cap(g*root(3)/2,q(782))
u=q(782)*h
m=seg(4-u,4+u)
v=7-seg(0,u.sq())-m.sq()/3
cap(0,v)
cap(v,m.sq()/6)
prod=m.sq()*m/27-m*v/6+v*root(v)/(3*root(6))
cap(prod,q(157))
cap(8*q(782)*q(157),99)
cap(g/(2*q(48)),10)
cap(q(1276)/2+10,17)
cap(root(6)*17,49)
cap(q(86).sq()+q(25)+q(640)*h,1)
log('four-ray product',prod)
# Near-phase branch
a=q(15)
z=rough.threshold
assert z.l*40<=23*S<=z.h*40
E=142*h
V=794*h
y=(3-(9-V+a*(3-E))/(3+E+7*a)).hi()
b=5*a+E
cap(0,y)
for _ in range(10):
    t=((V+b.sq()+5*a.sq())/(6-2*y-2*b)).hi()
    cap(0,t)
    cap(t,y)
    y=t
cap(y,q(18))
cap(y+b,q(94))
cap(q(81),root(1-z.sq()))
cap(71*h,4*q(81)-2-root(y))
t=q(43)
cap(y,t.sq()*(1-t.sq()/24).sq())
cap(1,q(103)*(1-t.sq()/24).sq())
phi=q(103)*y+((y+b).sq()+5*a.sq())/(4*(1-z.sq()))
cap(phi,q(542,1000))
cap(2*root(2*phi),2*q(314)/3)
G=g*h+root(2*phi/3)
r0=q(1040)*h/3+G.sq()/18
cap(q(98).sq(),1-r0)
d=root(G.sq()/6+3*(r0/q(198)).sq())
cap(d,q(25))
log('near d_loss, phase square, Gram, alignment',y,phi,G,d)
# Noncovariant part and two-step gap estimate
cap(q(1,3)+2/(3*root(3)),q(72))
cap(q(72).sq()+q(8,9),q(141))
cap(root(q(141)+q(4,9))+root(6),q(382))
d=q(25)
g0=q(150)*root(1-q(141)*d.sq())-q(382)*d
cap(q(3),g0)
rho=q(13,1000)
cap(f*h/q(3),rho)
n=q(72)*d+2*rho/3
g1=q(150)*root(1-n.sq())-root(n.sq()+4*d.sq()/9)-2*d-rho
cap(q(24),g1)
R=q(151,100000)
cap(f*h/q(24),R)
# Four independent WH overlaps, then the small coordinate in one of 4 bases
E=f*h/root(18)+2*R.sq()/3
cap(E,q(87,1000000))
cap(q(50)+2*E/3,q(667,1000).sq()+(1-q(667,1000)).sq()/2)
for t in (q(1,3),q(667,1000)):
    cap(q(33).sq(),t*(1-t)/2)
for ab,K in [(q(33),B(1)),(q(49),q(197))]:
    c2=E*(5/(6*root(6)*ab)+14/(9*K))/root(3)
    diff=c2+4*E/(3*K)
    cap(q(49),(1-c2-diff)/2)
    cap(q(197),2-3*c2-diff)
    result=R+R.sq()/9+root(c2+diff/2)
    log('orbit R, WH E, c^2, (a-b)^2, distance',R,E,c2,diff,result)
cap(result,q(67,5000))
cap(q(67,5000),q(7,400))
print('PASS')
