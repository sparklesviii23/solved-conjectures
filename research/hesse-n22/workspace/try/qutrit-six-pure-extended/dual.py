"""Recover the numerical moment solution before the Bernstein change of variables."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'qutrit-dual-autopsy'))
import solver,recover
from matrixcap import *
import json,gzip
def build(d):
    vis=Q(env("VIS",".79313"))
    orig=tensor.rankselect
    nodes=[]
    def select(C,B):
        out=orig(C,B)
        loc=sys._getframe(1).f_locals
        keys=list(loc['dic'])
        nodes.extend([(loc['i'],loc['j'],*keys[h]) for h in out])
        return out
    tensor.rankselect=select
    tensor.auxiliary=enhanced
    info=setup(d,(1-vis)/3)
    recover.ids[id(info[0])]=nodes
    solver.solve([info],int(env("IT",65)),float(env('TOL',1.e-10)))
def view(fn):
    root=json.load(gzip.open(fn+'.json.gz'))['layers'][0]
    D={}
    for (i,j,*key),a in root['moments']:
        u,v=co(i,.1295,1),co(j,.1295,1)
        for k,r in enumerate(u):
            for l,s in enumerate(v):
                t=k,l,*key
                D[t]=D.get(t,0)+a*r*s
    def fun(p):
        return sum(float(t)*D.get(k,0) for k,t in p.items())
    def F(p=one,a=0,b=0,i=2,M=I):
        return fun(orient(i,[(wt((a,b)),M*p)]))
    tri=herm(0,1,2).tr()*Q(1,2)
    m=xx-2*tri+x*y
    t=tri-x*y
    print(fn,'base',F(),'weights',F(one,1),F(one,2),F(one,1,1))
    print('s',5*F(one,1),'sum squares',5*F(one,2),'S',5*F(one,1,i=0),'traceAZ',5*F(one,1,i=0,M=Z))
    print('cost  a b     E  x y x^2 y^2 xy overlap tri m d d^2 xym')
    for i,op,L in [(2,I,'pure'),(0,I,'cost'),(0,Z,'costZ')]:
        for a,b in [(0,0),(1,0),(1,1),(2,0),(2,2)]:
            val=F(one,a,b,i,op)
            if abs(val)<1e-8:continue
            print(L,a,b,round(val,5),*(round(F(k,a,b,i,op)/val,5) for k in [x,y,x*x,y*y,x*y,xx,tri,m,t,t*t,x*y*m]))
    print('stationarity',max(abs(fun(cols[0])) for _,n,cols in list(signblocks('min2'))[:-1]))
    for key,n,cols in extra():
        A=np.zeros((n,n))
        h=0
        for i in range(n):
            for j in range(i+1):
                A[j,i]=A[i,j]=fun(cols[h])/(1 if i==j else 2)
                h+=1
        print(key,np.linalg.eigvalsh(A).round(7))
if __name__=='__main__':
    if len(sys.argv)>1:build(int(sys.argv[1]))
    view(env('SAVE'))
