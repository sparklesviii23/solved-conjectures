from cost_kernel import *
# Averages over the other ordinary index.  Each row represents
# [C0^* M C0, C0^* M C1+C1^* M C0, C1^* M C1].
def mcap():
    h=I-Z
    hx=herm(0,2)-Z*(2*x)
    hxh=X-herm(0,2)+Z*x
    a=[h,hx,Z*(x*(1-x))]
    f=[hxh,hx*(1-x),Z*(x*(1-x)*(1-x))]
    b=[[I,herm(0,2),Z*x],[X,herm(0,2),Z*x],[Y,herm(1,0,2),Z*(x*xx)]]
    rng=int(env("MC",1))
    for k in range(4):
        rows=[]
        for i in range(3):
            bg=[(O,b[0][i]),(U,b[1][i]*(-1)),(V,b[2][i]*(-4))]
            adj=[(O,a[i]*3),(U,a[i]*(-1)),(V,a[i]*(-4))]+[(w,m*(-1)) for w,m in bg]
            if k in (0,1):rows.append(bg if not k else adj)
            else:
                q=bg if k==2 else adj
                fa=f[i] if k==2 else a[i]*(1-x)-f[i]
                ll=[(O,a[i])]+[(w,m*(-1)) for w,m in q]
                rows.append(ll+[(mul(U,w),m*(0-x)) for w,m in ll]+[(U,fa*(-1))])
        for h0 in ([O,U,sub(O,U)] if k<2 else [O]):
            for h1 in [one,x,Q(env('XI','.637415'))-x]:
                basis=[(s,[one,x,x*x][t]) for s in range(2) for t in range(rng+1)]
                cols=[]
                for l,(i,p) in enumerate(basis):
                    for j,q in basis[:l+1]:
                        t=1 if i!=j or p==q else 2
                        cols.append(orient(0,[(mul(w,h0),m*(p*q*h1*t)) for w,m in rows[i+j]]))
                yield ('capacity_matrix',k),len(basis),cols
def enhanced(a):
    yield from joint(a)
    yield from mcap()
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=enhanced
    info=setup(int(sys.argv[1]),(1-vis)/3)
    solver.solve([info],int(env("IT",75)),float(env('TOL',2.e-8)))
