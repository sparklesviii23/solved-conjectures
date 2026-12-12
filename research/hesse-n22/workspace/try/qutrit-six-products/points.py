from family import *
def group(num):
    rng=np.random.default_rng(763)
    P=equal(9)+geom(num)
    for x in [.2,.25,1/3]:
        P.extend([vectors(x,0.,0.,0)])
    P.extend([vectors(1/9,1/9,1/3,np.pi/2),vectors(0.,0.,1.,0)])
    # Gram directions carried to both determinant faces of 0 <= G <= 2I.
    for i in range(num):
        H=rng.standard_normal((3,3))
        if i%2:H=H+1j*rng.standard_normal((3,3))
        H=np.tril(H,-1)+np.tril(H,-1).conj().T
        a=np.linalg.eigvalsh(H)
        H=H/max(abs(a))
        G=np.eye(3)+[1,.9,.72,rng.uniform()][i%4]*H
        l,u=np.linalg.eigh(G)
        P.append(u*np.sqrt(l.clip(0)))
    return [p for p in P if np.linalg.eigvalsh(p@p.conj().T)[-1]<=2.000000001]

def edge():
    # Equilateral triples and one-orthogonal-slot cases
    g=[]
    for x in np.unique(np.r_[np.linspace(.1,1/3,11),.25,.3,.32,1/3]):
        t=min(1.,max(0.,(1-3*x)/(2*x**1.5)))
        for v in np.unique([-t,-t*.5,0,t*.5,t]):
            g.append(vectors(x,x,x,np.arccos(v)))
    for x in np.unique(np.r_[np.linspace(.05,1.,17),.25,1/3]):
        g.append(vectors(0.,0.,x,0.))
    # Generic boundary G or 2I-G singular, including the intersection.
    for x in [.01,.1,.2,.3,1/3,.4,.5,.75,.9]:
        for y in np.unique(np.r_[np.linspace(.001,(1-x)/2,4),min(x,(1-x)/2)]):
            for d in [0,min(1-x-y,.25*np.sqrt(y))]:
                z=1-x-y-d
                if z<=1.e-10:continue
                t=d/(2*np.sqrt(x*y*z))
                if t>1+1.e-12:continue
                for v in np.unique([-min(1.,t),min(1.,t)]):
                    g.append(vectors(x,y,z,np.arccos(v)))
    return g
def testset(num):
    from hold import points
    return group(num)+edge()+points(num,seed=550)
