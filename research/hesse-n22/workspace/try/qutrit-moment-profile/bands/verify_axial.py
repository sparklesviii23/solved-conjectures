"""Exact planted-qubit profiles with an additional axial inequality."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations_with_replacement

from pairs import polynomials, required_cells, plus, variable_times, binverse
from conditional import polygon, check_polar

ONE=(1,0,0,0)
X=(0,1,0,0)
def verify(data, collect=None):
    v,ml,mh=map(F,(data['v'],data['ml'],data['mh']))
    assert 0<v<1 and 0<ml<=mh<=1
    P=list(map(F,data['P']));S=list(map(F,data['S']));scale=data['scale']
    assert P[0]==0 and P[-1]==F(1,3) and 0<S[0]<=ml and S[-1]>=(3/(1-v)-2)*mh
    assert all(a<b for seq in (P,S) for a,b in zip(seq,seq[1:]))
    table={tuple(n):tuple(F(x,scale) for x in row) for n,row in zip(data['nodes'],data['values'],strict=True)}
    assert all(len(row)==8 and min(row[4:])>=0 for row in table.values())
    mu,nu,h,eta=map(F,data['multipliers'])
    assert mu<=0 and min(h,eta)>=0
    assert all(row[4]+row[5]>=eta for row in table.values())
    qubit_visibility=F(81649,100000)
    assert qubit_visibility**2<F(2,3)
    beta=(1-qubit_visibility)/2
    axial=(1-v/F(793253,10**6))/3
    assert axial>=0
    kappa=1-beta
    alpha=(1-v)/3;k=F(1,2)-alpha
    w,same,bx,by,U,V=polynomials(v)
    cells=list(required_cells(v,ml,P,S));inv3=binverse(3);inv2=binverse(2)
    for ip,js in cells:
        vertices=[table[ip+i,js+j] for i,j in product(range(2),repeat=2)]
        assert vertices[1][4]>=vertices[0][4] and vertices[3][4]>=vertices[2][4]
        values=[]
        for i in range(4):
            x=F(i,3);p=(1-x)*P[ip]+x*P[ip+1];line=[]
            for j in range(3):
                y=F(j,2);s=(1-y)*S[js]+y*S[js+1]
                weights=((1-x)*(1-y),(1-x)*y,x*(1-y),x*y)
                A,B,C,D,lam,rho,theta,axis=[sum(k*r[g] for k,r in zip(weights,vertices)) for g in range(8)]
                bound=(w-v)*s+3*v*same*s*p*p+3*(A*(1-p)+B*(F(1,3)-p)+C/3+D*(1-p*s))
                bound+=lam*(alpha*s-k*mh)+h*(2*alpha-v*mh/3)-nu*(s-1)-F(1,10**12)
                bound+=eta*ml/6-rho*((1-2*alpha)*mh-alpha*s)/2+theta*alpha*s
                bound+=axis*axial*(3+s*(1-3*p))
                line.append(p*bound-mu*(1-9*p))
            values.append(line)
        for i,j in product(range(4),range(3)):
            val=sum(inv3[i][a]*inv2[j][b]*values[a][b] for a,b in product(range(4),range(3)))
            if val<0:raise ArithmeticError(f"row {ip,js} negative Bernstein coefficient {val}")
    pinched=data.get('pinched',False)
    switched=data.get('switched',False)
    assert not switched or pinched
    if pinched:
        from pinching import pinched_gain
    count=0

    def pair(pt,ut,domain,record=None):
        nonlocal count
        p,s,values=pt
        u,t,others=ut
        pl,sl,sh,ul,tl,th=domain
        c1=1-2*alpha-alpha*tl/sh;c2=1-2*alpha-alpha*sl/th
        if min(c1,c2)<0 or pl*sl+ul*tl+(1-pl-ul)*ml>1:
            return
        xmax=min(F(1),(1-3*pl)*(1-3*ul)/(9*pl*ul)) if pl and ul else F(1)
        A,B,C,D,la,_,tha,axa=values;E,G,H,J,lb,_,thb,axb=others
        good=alpha*(la*t+lb*s)/2+(alpha-beta)*(tha*t+thb*s)
        base=plus((s*u+t*p,U),(s*p+t*u,V),(-A-E-D*t-J*s+good,ONE),
                  (-B-G-good-axial*(axa*t+axb*s),X))
        one=plus((s*u,by),(-s*p,bx),(-C+thb*s*beta,ONE),(-thb*s*kappa-axb*s,X))
        two=plus((t*p,by),(-t*u,bx),(-H+tha*t*beta,ONE),(-tha*t*kappa-axa*t,X))
        charge=h+(la+lb)/2
        if pinched:
            count+=pinched_gain(base,one,two,charge,s,t,(sl,sh,tl,th),c1,c2,v,xmax,record,
                                (alpha,beta,tha,thb) if switched else None)
            return
        for y,z,(a0,b0) in polygon(c1,c2,sl/th,tl/sh,v,F(1)):
            bounds=(a0,min(b0,xmax))
            if bounds[0]>bounds[1]:
                continue
            poly=plus((1,base),(y[0],one),(y[1],variable_times(one)),
                              (z[0],two),(z[1],variable_times(two)))
            cost=tuple(charge*(s*ya+t*za) for ya,za in zip(y,z))
            if not check_polar(poly,cost,bounds):
                if record is not None:
                    record(y,z,bounds)
                    continue
                raise ArithmeticError(f"interval {tuple(map(float,bounds))} y={y}, z={z}")
            count+=1
    local=data.get('local',False)
    assert isinstance(local,bool)
    cell_set=set(cells)
    active=sorted({(ip+i,js+j) for ip,js in cells for i,j in product(range(2),repeat=2)})
    deferred=set()
    successful=set()
    actual_nodes={(P[i],S[a]):(i,a) for i,a in active}

    def incident(n):
        i,a=n
        return {cell for cell in product((i-1,i),(a-1,a)) if cell in cell_set}

    for n,m in combinations_with_replacement(active,2):
        i,a=n;j,b=m
        pl,ul=P[max(0,i-1)],P[max(0,j-1)]
        sl,sh=S[max(0,a-1)],S[min(len(S)-1,a+1)]
        tl,th=S[max(0,b-1)],S[min(len(S)-1,b+1)]

        def record(y,z,bounds,A=0,B=0):
            if len(collect)>3000:
                raise ArithmeticError("collected 3,000 samples")
            for k in range(5):
                x=bounds[0]+(bounds[1]-bounds[0])*k/4
                y0=y[0]+y[1]*x
                z0=z[0]+z[1]*x
                gain=x*(A*y0+B*z0)/2
                collect.append([n,m,float(x),float(y0),float(z0),float(gain)])

        try:
            pair((P[i],S[a],table[n]),(P[j],S[b],table[m]),(pl,sl,sh,ul,tl,th),
                 None if collect is None else record)
        except ArithmeticError as exc:
            if not local or collect is not None:
                raise ArithmeticError(f"pair {n},{m}: {exc}") from exc
            deferred.update(tuple(sorted((ni,mi))) for ni,mi in product(incident(n),incident(m)))
        else:
            successful.add((n,m))

    if deferred:
        print("Refining",len(deferred),"cell pairs on the exact interpolation grid",flush=True)

    @lru_cache(maxsize=2048)
    def node(cell, p, s):
        i,j=cell
        x=(p-P[i])/(P[i+1]-P[i])
        y=(s-S[j])/(S[j+1]-S[j])
        corners=[table[i+a,j+b] for a,b in product(range(2),repeat=2)]
        return p,s,tuple(sum(weight*corner[k] for weight,corner in
                         zip(((1-x)*(1-y),(1-x)*y,x*(1-y),x*y),corners,strict=True))
                         for k in range(8))

    def cover(n,m,box,depth=0):
        (pl,ph),(sl,sh),(ul,uh),(tl,th)=box
        domain=pl,sl,sh,ul,tl,th
        for p,s,u,t in product(*box):
            ni=actual_nodes.get((p,s))
            mi=actual_nodes.get((u,t))
            if ni is not None and mi is not None and tuple(sorted((ni,mi))) in successful:
                continue
            try:
                pair(node(n,p,s),node(m,u,t),domain)
            except ArithmeticError as exc:
                if depth>=10:
                    raise ArithmeticError(f"adaptive pair {n},{m}, depth {depth}: {exc}") from exc
                axis=(0,2,1,3)[depth%4]
                lo,hi=box[axis]
                midpoint=(lo+hi)/2
                for half in ((lo,midpoint),(midpoint,hi)):
                    new_box=box[:axis]+(half,)+box[axis+1:]
                    cover(n,m,new_box,depth+1)
                return

    for n,m in sorted(deferred):
        i,a=n;j,b=m
        cover(n,m,((P[i],P[i+1]),(S[a],S[a+1]),(P[j],P[j+1]),(S[b],S[b+1])))

    if collect is not None and collect:
        print("Found exact-check failures",len(collect),flush=True)
        return v,ml,mh
    print("Verified axial and planted-qubit qutrit band",v,ml,mh,"cells",len(cells),"pair vertices",count,flush=True)
    return v,ml,mh
