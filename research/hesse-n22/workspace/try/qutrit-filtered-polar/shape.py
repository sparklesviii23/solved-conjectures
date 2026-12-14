from sec import *
def avg(y,R):
    s=y/3
    D=np.roll(y,1)*np.roll(y,2);h=D/D.sum();n=h@h;b=1.5*(3-R)/D.sum()
    G=(h-.3333333333333333)/2+b*(s-1/3)
    c=(1-b)**2-.75*n
    X=h*h-n/3;W=2*(1-b)*G
    sig=3/16*sum((W-.75*X)**2)+9/256*sum(X*X)
    k=(1-n)*np.sqrt(R/3)
    AA=(c*c+2*c*3/16*(G@G)+(np.sqrt(sig)+np.sqrt(18/16)*(G@G))**2)
    sq=k*k*3/8-AA
    plain=k*(.60130-.155*3/16*sum((s-1/3)**2))-c-3/16*sum(G*G)
    return np.array([sq,plain,max(sq,plain)])
def param(t,r):
    a=np.array([1,t,t*r])
    return 3*a/a.sum()
if __name__=='__main__':
    for t in (1,.8,.55,.35,.2,.1,.05,.01,.001):
        line=[];k=0
        for r in (.087,.15,.25,.35,.5,.75,.9,1):
            y=param(t,r);R=sum(upper(y));D=avg(y,R)
            k+=D[2]<=-1.e-10
            line.append('/'.join('%.5f'%x for x in D[:2]))
        print('t',t,'bad',k,' '.join(line))
