"""A physical rational-data family for auditing the unjoined middle trace region."""
from fractions import Fraction as F

def family(flux,e,small,label=0):
    """Three equally spaced phases per support plane. All returned invariants are real."""
    c=[];masses=[]
    for g in range(3):
        d=[0,0,0]
        d[(g+1)%3]=flux[(g+1)%3]
        d[(g+2)%3]=1-flux[(g+2)%3]
        t=sum(d)
        c.extend([t/3]*3)
        masses.append([z/t for z in d])
    I=range(9)
    x=[];p=[]
    for i in I:
        g=i//3
        xr=[];pr=[]
        for j in I:
            h=j//3
            if h==g:
                a=masses[g][(g+1)%3]
                z=1 if i==j else 1-3*a*(1-a)
            else:
                z=sum(a*b for a,b in zip(masses[g],masses[h]))
            r=masses[h][g]
            xr.append(z)
            pr.append((1-e[i])*r+e[i]*(1-r-z))
        x.append(xr);p.append(pr)
    s=[(3-small*c[label])/(3-c[label])]*9
    s[label]=small
    return c,x,p,s

def verify():
    from pairs import polynomials
    from rows import root_upper
    from bounded import row_bound
    v=F(143,200)
    alpha=(1-v)/3
    beta=(1-F(81649,100000))/2
    flux=[F(k,100) for k in (48,35,63)]
    eig=[F(k,100) for k in (48,50,49) for _ in range(3)]
    c,x,p,s=family(flux,eig,F(63,100))
    I=range(9)
    w=[ci/3 for ci in c]
    assert sum(w)==1 and sum(wi*si for wi,si in zip(w,s))==1
    assert all(sum(c[j]*x[i][j] for j in I)==1 and sum(c[j]*p[i][j] for j in I)==1 for i in I)
    E=sum(c[i]*c[j]*x[i][j]**2 for i in I for j in I)-F(3,2)
    Q=[sum(c[j]*p[i][j]**2 for j in I) for i in I]
    ub=sum(w[i]*s[i]*row_bound(c,x,p,i,E) for i in I)
    pairs=[];plants=[]
    for i in I:
        pair=alpha*s[i]
        plant=alpha*s[i]
        for j in I:
            z=x[i][j]
            a,b=s[i]*p[i][j],s[j]*p[j][i]
            disc=root_upper((1-z)*(a+b)**2+z*(a-b)**2)
            pair+=c[j]*(alpha*(1-z)*s[j]-(a+b-disc)/2)/2
            switch=(alpha-beta)*(1-z)*(s[i]-s[j])-(1-2*beta)*a+((1-beta)*z-beta)*b
            plant+=c[j]*((alpha-beta)*(1-z)*s[j]+(beta-(1-beta)*z)*b+max(0,switch))
        pairs.append(pair+max(s[r]*(alpha-F(1,2)+p[r][i]/2) for r in I))
        plants.append(plant)
    raw,same,bx,by,U,V=polynomials(v)
    val=lambda f,z: sum(a*z**k for k,a in enumerate(f))
    star=raw-v+3*v*same*sum(w[i]**3*s[i] for i in I)
    for i in I:
        for j in I:
            if i==j:continue
            z=x[i][j]
            row=w[j]*val(U,z)+w[i]*val(V,z)+(w[j]*val(by,z)-w[i]*val(bx,z))*p[i][j]
            star+=3*w[i]*s[i]*w[j]*row
    assert max(pairs)<0 and max(plants)<0 and ub>alpha and star>0
    print('Explicit physical central tuple, m',min(s),'E',E,'c by group',*c[::3],
          'Q by group',*Q[::3],flush=True)
    print('Conditional-pair maximum <=',F((max(pairs)*100000).__ceil__(),100000),
          'planted maximum <=',F((max(plants)*100000).__ceil__(),100000),
          'bounded polar allowance exceeded; exact distinct STAR surplus >=',F((star*100000).__floor__(),100000),flush=True)
