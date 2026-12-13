from loss import *
def slacks(q):
    v=q['V'].item();y=q['price'];r=q['row']
    A=pair.raw(r)
    c=np.einsum('tijk,i->tjk',A,y)
    s=c.trace(axis1=1,axis2=2).real
    C=c-(1-v)/3*s[:,None,None]*np.eye(3)
    binary=np.stack([C[i]-C[j]+v*s[j]*np.eye(3)for i,j in pair.permutations(range(3),2)])
    ternary=C-np.einsum('i,ijk->jk',y[9:17],pair.H)-np.array([y[17],y[18],-y[17]-y[18]])[:,None,None]*np.eye(3)
    assert np.min(np.linalg.eigvalsh(c)[:,1][1:])>0.
    print('V',v,'eigen minima binary and ternary',np.linalg.eigvalsh(binary)[:,0],np.linalg.eigvalsh(ternary)[:,0])
    score=y@q['H']@y
    print('negative H',score,'relative',score/(y@y),'cut', (v-vh)/(1+2*v))
    assert min(np.linalg.eigvalsh(binary).min(),np.linalg.eigvalsh(ternary).min())>8.e-8 and score<0
def boundary(j):
    i,x=j
    s,_,r=centers[i]
    def d(v):return score(v,s,x,r,550)
    def g(v):return opt(v,s,x,r,1.e-7)
    a=V0;b=.7945
    def root(f):
        l=a;u=b
        assert f(l)>0
        if f(u)>0:return None
        for _ in range(13):
            m=(l+u)/2
            if f(m)>0:l=m
            else:u=m
        return (round(l,9),round(u,9))
    return i,x,root(d),root(g)
def rows():
    return [(0,[.43749999,.4475985,.39472599,.78971043]),
            (0,[.43749999,.45091281,.37332878,.77299736]),
            (1,[.44527504,.44531249,.38392265,.78442775]),
            (2,[.44530252,.45079551,.36735908,.78075378]),
            (3,[.45542157,.45529487,.31429932,.77116307]),
            (3,np.load('witness.npz')['point'].tolist())]
if __name__=="__main__":
    slacks(np.load('witness.npz'))
    for i in rows():print('band, point, relaxed sign switch, feasible switch',*boundary(i),flush=True)
    for v in [V0,.79318,.79325,.79330,.79340,.79349]:
        print('conditional cutoff',v,(v-vh)/(1+2*v))
