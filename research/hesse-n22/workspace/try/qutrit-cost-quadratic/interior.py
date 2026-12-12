from quadratic import *
def liftgrid(g,levels=2):
    # Add representative interior points of the pair cost polygons.
    ii,jj=g.i,g.j;x=g.x
    s,t=g.s[ii,None],g.s[jj,None]
    r=(s-t)/(s+t);h=1-np.sqrt(1-r*r)
    Y,Z=g.y,g.z
    a=Y.max(axis=0);b=Z.max(axis=0)
    y=[];z=[]
    for j in range(1,levels+1):
        for k in range(1,levels+1):
            u=a*(j/levels);v=b*(k/levels)
            ok=((s*u+t*v)<=(s+t)*g.v*np.sqrt(1-x)+1e-10)&(s*u-t*v>=(s-t-(1-2*g.al)*s+g.al*t)*(1-x)-1e-10)&(s*u-t*v<=(s-t+(1-2*g.al)*t-g.al*s)*(1-x)+1e-10)
            y.append(u*ok);z.append(v*ok)
    # include all radial midpoints
    g.y=Y=np.concatenate([Y,Y/2,y])
    g.z=Z=np.concatenate([Z,Z/2,z])
    g.Q=(1-np.sqrt(1-x))*.5*(s*Y+t*Z)-x*.5*(r*(s*Y-t*Z)-h*np.sqrt(1-x)*(s*Y+t*Z))
    return g
def check(src,N=6,m=.4):
    Z=np.load(src)['Z']
    g=Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[m*np.geomspace(1,10,N+1),1]),lo=m)
    e=Pair(g,2,2,199)
    print('sample',Z[-1],e.paircuts(Z))
    g=liftgrid(g,4)
    print('interior',e.paircuts(Z))
    a=e.a;t=Z[:e.d];a.changeColsBounds(e.d,np.arange(e.d,dtype=np.int32),t,t)
    for it in range(18):
        a.run()
        z=np.array(a.getSolution().col_value)
        val,k=e.paircuts(z)
        print(it,'margin',z[-1],'gap',val,k,flush=True)
        if not k:break
if __name__=='__main__':check(sys.argv[1],int(sys.argv[2]))
