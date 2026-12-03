"""Rigorous fixed-contact polar certificate, including whitening of all inputs."""
from fractions import Fraction as F
from replay import Ball, eye, outer, summ, invroot, projector, interval

def certify(row,d,fresh=False):
    I=eye(d)
    raw=[Ball([[z] for z in vec]) for vec in row['f']]
    W=invroot(summ([outer(v) for v in raw]),I)
    f=[W@v for v in raw]
    E=[outer(v) for v in f]
    if fresh:
        weights=[interval(e.tr()) for e in E]
        assert max(x for x,y in weights)>min(y for x,y in weights)
        reached={0}
        for _ in f:
            reached|={j for i in reached for j in range(len(f))
                      if interval((f[i].adj()@E[j]@f[i]).tr())[0]>0}
        assert len(reached)==len(f)
    A=[outer((I-projector(e))@Ball(z)) for e,z in zip(E,row['cost_factors'])]
    ix,ids,raw=row['polar']
    assert len(set(ix))==len(ids)==len(ix)==d
    T=Ball([list(a) for a in zip(*[[x[0] for x in f[j].m] for j in ix])],sum(f[j].e for j in ix))
    U=T@invroot(T.adj()@T,Ball(raw))
    cost=F(0);trace=F(0)
    for k,j in enumerate(ids):
        u=Ball([[r[k]] for r in U.m],U.e)
        cost+=interval((u.adj()@A[j]@u).tr())[1]
        trace+=interval(A[j].tr())[0]
    assert trace>0
    return 1-d*cost/trace
