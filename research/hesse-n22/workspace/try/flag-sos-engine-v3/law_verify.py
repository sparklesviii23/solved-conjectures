"""Exact independence audit relative to a finite rational single-label law."""
from fractions import Fraction as F
from math import prod
from itertools import product
from model_v3 import build_model
from model_v2 import canonical,moment_name
from verify_flag_sos_v2 import check_primal

def verify(law_doc,primal_doc):
    law=[{k:F(x) for k,x in r.items()} for r in law_doc]
    assert 1<=len(law)<=9 and all(0<r['p']<=F(1,3) and r['s']>0 and 0<=r['g']<=r['s'] and 2*r['q']==r['s']**2+r['g']**2 for r in law)
    def av(kinds):return sum(r['p']*prod(r[k] for k in kinds) for r in law)
    assert av(())==av(('s',))==1
    v=F(primal_doc['v']);mode=primal_doc['mode']
    box=tuple(tuple(map(F,iv)) for iv in primal_doc['box'])
    means=[3*av(('p',)),av(('s','s')),av(('q',)),3*av(('p','s'))]
    assert box==tuple((m,m) for m in means)
    model=build_model(v,mode,box)
    values=check_primal(primal_doc['certificate'],model)
    one=disc=0
    for name,word in model['monomials'].items():
        all_labels={i for t in word for i in t[1:]}
        left=list(word);fac=F(1)
        for i in all_labels:
            block=[t for t in word if i in t[1:]]
            if all(t[1:]==(i,) and t[0] in ('p','s','q','g') for t in block):
                fac*=av([t[0] for t in block])
                for t in block:left.remove(t)
        if len(left)==len(word):continue
        if not left:
            assert values[name]==fac;one+=1
        else:
            residual=moment_name(canonical(tuple(left)))
            assert values[name]==fac*values[residual];disc+=1
    # Pointwise trace-word upper bounds obtained directly from the actual
    # marginal law. Each cost A_i has norm (s_i+g_i)/2, trace s_i.
    # For two costs |Tr(A_i A_j)| <= s_i*||A_j|| for every orientation.
    def bound(word,rs):
        y=F(1)
        for kind,*labels in word:
            rows=[rs[n] for n in labels]
            if kind in ('p','s','q','g'):y*=rows[0][kind]
            elif kind in ('x','b','im'):pass
            elif kind=='a':y*=(rows[1]['s']+rows[1]['g'])/2
            elif kind=='e':y*=((rows[1]['s']+rows[1]['g'])/2)**2
            elif kind=='z':
                y*=min(rows[0]['s']*(rows[1]['s']+rows[1]['g']),rows[1]['s']*(rows[0]['s']+rows[0]['g']))/2
            else:return None
        return y
    # This small exact subset suffices to exhibit an impossible orientation
    # moment even after the disconnected products above are enforced.
    worst=(F(0),'',F(0),F(0))
    for name,word in model['monomials'].items():
        arity=1+max(i for term in word for i in term[1:])
        if arity!=2 or not any(t[0] in ('z','e','a') for t in word):continue
        if any(t[0] not in ('x','a','s','p','e','g','q','z') for t in word):continue
        ub=sum(rs[0]['p']*rs[1]['p']*bound(word,rs) for rs in product(law,repeat=2))
        deficit=abs(values[name])-ub
        if deficit>worst[0]:worst=(deficit,name,values[name],ub)
    return dict(frame_scalars=list(map(str,means)),exact_marginal_moments=one,
                additional_disconnected_products=disc,word_bound_violation=list(map(str,worst)))
