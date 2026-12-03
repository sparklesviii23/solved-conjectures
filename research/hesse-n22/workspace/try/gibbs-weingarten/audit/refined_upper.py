"""Conditional interlacing and fixed-basis spectral upper bounds."""
from functools import lru_cache
from fractions import Fraction as F
from math import prod, factorial
from itertools import combinations
from gibbs_interval import I, SCALE, exp, normalize_weights, nth_root, sphere_mgf, spectrum

def rank_two_4(eigenvalues):
    """Confluent HCIZ for source (0,0,1,1), using a larger simple spectrum."""
    assert len(eigenvalues)==4
    grid=4096
    nodes=[]
    for x in eigenvalues:
        up=F(-((-x.hi*grid)//SCALE),grid)
        nodes.append(max(up,nodes[-1]+F(1,grid)) if nodes else up)
    value=I(0)
    terms=[]
    for subset in combinations(range(4),2):
        other=set(range(4))-set(subset)
        denom=prod(nodes[i]-nodes[j] for i in subset for j in other)
        e=sum(nodes[i] for i in subset)
        terms.append((e,denom))
        value+=exp(I(e))/denom
    # After scaling all eigenvalues by h the denominator scales by h^4.
    # Constant and linear Taylor coefficients are 1 and Tr(B)/2.
    for n in range(6):
        coefficient=sum(12*e**n/den for e,den in terms)/factorial(n)
        assert coefficient==([0]*4+[1,sum(nodes)/2])[n]
    return (12*value).upper()

def upper(g, beta, v, weights):
    w=normalize_weights(weights)
    t=(1-I(v))/g.d
    @lru_cache(None)
    def eigen(i):
        return spectrum(g.cost[i],I(0),g.s[i])
    # Scalar convexity on a diagonally measured Hermitian matrix followed
    # by its complete basis sum and arithmetic-geometric mean.
    deterministic=sum(w[i]*exp(beta*t*s)*sum(exp(-beta*l) for l in eigen(i))/g.d
                      for i,s in enumerate(g.s))**g.d
    @lru_cache(None)
    def factor(ref,i,m,n):
        if ref==i:return I(1)
        eig=[-l for l in reversed(eigen(i))] if ref<0 else g.pair_spectrum(ref,i)
        return nth_root(sphere_mgf([n*beta*l for l in eig[-m:]]),n)
    @lru_cache(None)
    def upper_product(ref,labels,m):
        if not labels:return I(1)
        choices=[]
        for n in range(1,len(labels)+1):
            for group in set(combinations(labels,n)):
                rest=list(labels)
                for i in group:rest.remove(i)
                bound=upper_product(ref,tuple(rest),m-n)
                for i in group:bound*=factor(ref,i,m,n)
                choices.append(bound.hi)
        return I.raw(0,min(choices))
    total=I(0)
    for labels,ways,sum_s,bound in g.base(beta):
        mass=I(ways)
        if len(set(labels))>1:
            choices=[bound.hi]
            for ref in set(labels)|{-1}:
                others=tuple(i for i in labels if i!=ref)
                pref=exp(-beta*g.s[ref]) if ref>=0 else I(1)
                choices.append((pref*upper_product(ref,others,g.d)).hi)
            if g.d==4 and len(set(labels))==2 and labels.count(labels[0])==2:
                a,b=labels[0],labels[-1]
                binary=exp(-beta*g.s[a])*rank_two_4([beta*l for l in g.pair_spectrum(a,b)])
                choices.append(binary.hi)
            bound=I.raw(0,min(choices))
        for i in labels:mass*=w[i]
        total+=mass*exp(beta*t*sum_s)*bound
    return I.raw(0,min(deterministic.hi,total.hi))

if __name__=='__main__':
    from fractions import Fraction as F
    import json
    from pathlib import Path
    from fixtures_exact import repaired
    from gibbs_interval import Gibbs
    data=json.loads((Path(__file__).parent/'replay_data.json').read_text())
    for row in data['candidates']:
        if row['dimension']!=4 or row['prior']!='em' or row['beta']>=16:continue
        c,A=repaired(4,data['decimal_proposals'][row['name']])
        ans=upper(Gibbs(c,A),row['beta'],F(row['target']),[I(F(v)) for v in row['weights']])
        print(row['name'],ans,flush=True)
