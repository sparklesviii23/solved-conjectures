from harmonic import *
import json,gzip,math
for fn in sys.argv[1:]:
    raw=json.load(gzip.open(fn+'.json.gz'))['layers'][0]
    D={tuple(k):v for k,v in raw['moments']}
    dim=len(next(iter(D)))
    u0=float('.'+fn[1:3]) if dim==3 else None
    def fun(p):
        return sum(t*D.get(k[-dim:],0)*(u0**(k[0]+k[1]) if u0 else 1.) for k,t in p.items())
    def F(p=one,a=0,b=0,i=2,M=I):
        return fun(orient(i,[(wt((a,b)),M*p)]))
    tri=herm(0,1,2).tr()*Q(1,2)
    m=xx-2*tri+x*y
    t=tri-x*y
    print(fn,'base',F(),'weights',F(one,1),F(one,2),F(one,1,1))
    for i in [2,0]:
        for a,b in [(0,0),(1,0),(1,1),(2,0),(2,2)]:
            if dim==3 and a:continue
            val=F(one,a,b,i)
            if abs(val)<1e-8:continue
            print('za'[2-i-1] if i==0 else 'pure',a,b,round(val,5),
                  *(round(F(k,a,b,i)/val,5) for k in [x,y,x*x,y*y,x*y,xx,tri,m,t,t*t,x*y*m]))
    print('kernel spectra')
    for key,n,cols in extra():
        A=solver.np.zeros((n,n))
        h=0
        for i in range(n):
            for j in range(i+1):
                A[j,i]=A[i,j]=fun(cols[h])/(1 if i==j else 2)
                h+=1
        print(key,solver.np.linalg.eigvalsh(A).round(7))
