"""Certify a joint strict repair for two decorated classes on ac and pages on cb."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import inf

from branch_profiles import profiles


def closure(n, arcs):
    d = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for i,j,w in arcs:
        d[i][j] = min(d[i][j], w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    return d


def pareto(rows):
    top = []
    for row in sorted(set(rows), reverse=True):
        if not any(all(a >= b for a,b in zip(other,row)) for other in top):
            top.append(row)
    return top


@lru_cache(None)
def orientations(kind):
    # Local gates 0,1. The gate chord is accounted for on the skeleton.
    edges = [(0,2),(2,1)]
    if kind != 2:
        edges += [(2,3),(3,kind)]
    n = 3 if kind == 2 else 4
    return [closure(n, [(j,i,1) if sign else (i,j,1)
                       for (i,j),sign in zip(edges,signs)])
            for signs in product((0,1),repeat=len(edges))]


def contribution(entry,exit):
    return int(entry != inf and exit != inf),sum(1+d for d in (entry,exit) if d != inf)


def type_values(kind,skel,short,rev):
    gates = (0,2) if kind != 2 else (2,1)
    result=[]
    for d in orientations(kind):
        reverse_length = d[rev][1-rev]
        if reverse_length < short:
            continue
        score=0
        full=1
        for x in range(2,len(d)):
            enter=min(skel[0][v]+d[j][x] for j,v in enumerate(gates))
            leave=min(d[x][j]+skel[v][1] for j,v in enumerate(gates))
            ok,value=contribution(enter,leave)
            score+=value
            full &= ok
        result.append((int(short != inf and reverse_length == short),int(not full),score))
    return result


@lru_cache(None)
def class_options(types,count):
    # First count-1 copies can witness transit and deficiency. For count=3
    # the last type also receives every surplus copy in this box.
    buckets=defaultdict(set)
    if count==0:
        return {(0,0):[(0,0,0,0)]}
    for choices in product(types,repeat=count):
        flag=int(any(t[0] for t in choices)),int(any(t[1] for t in choices))
        last=choices[-1]
        buckets[flag].add((sum(t[2] for t in choices),sum(t[3] for t in choices),
                           last[2] if count==3 else 0,last[3] if count==3 else 0))
    return {flag:pareto(rows) for flag,rows in buckets.items()}


def skeletons(g):
    for ar,br,sa,sb in product(range(2),range(2),(2,3,inf),(2,inf)):
        arcs=[(1,0,1)]
        for gates,rev,back in [((0,2),ar,sa),((2,1),br,sb)]:
            v,w=gates[rev],gates[1-rev]
            arcs += [(w,v,1),(v,w,back)]
        d=closure(3,arcs)
        if d[0][1]<g:
            continue
        now=closure(3,arcs+[(0,1,g)])
        later=closure(3,arcs+[(0,1,g+1)]) if g==10 else now
        ok,c=contribution(now[0][2],now[2][1])
        growth=contribution(later[0][2],later[2][1])[1]-c
        types=[]
        for kind,sh,rev in [(0,sa,ar),(1,sa,ar),(2,sb,br)]:
            here=type_values(kind,now,sh,rev)
            there=type_values(kind,later,sh,rev)
            assert [v[:2] for v in here]==[v[:2] for v in there]
            types.append(tuple(sorted({(hit,bad,x,y-x) for (hit,bad,x),(_,_,y) in zip(here,there)})))
        yield sa!=inf,sb!=inf,not ok,c,growth,types


def compare(states,counts):
    polys=[set(),set()]
    for need_ac,need_cb,c_bad,base,growth,types in states:
        options=[class_options(ts,n) for ts,n in zip(types,counts)]
        for (f1,u),(f2,v),(f3,w) in product(*(d.items() for d in options)):
            if (need_ac and not (f1[0] or f2[0])) or (need_cb and not f3[0]):
                continue
            bad=bool(c_bad or f1[1] or f2[1] or f3[1])
            for a,b,c in product(u,v,w):
                polys[bad].add((base+a[0]+b[0]+c[0],growth+a[1]+b[1]+c[1],
                                a[2],b[2],c[2],a[3],b[3],c[3]))
    good,bad=map(pareto,polys)
    assert good and bad
    unresolved=[row for row in bad if not any(v[0]>row[0] and
                all(x>=y for x,y in zip(v[1:],row[1:])) for v in good)]
    return unresolved,max(row[0] for row in bad),max(row[0] for row in good)


def run():
    checked=mixed=independent=0
    margin=None
    leaf=((),())
    for g in range(2,11):
        states=list(skeletons(g))
        for left,right,pages in product(range(4),repeat=3):
            width=2+2*bool(left or right)+bool(pages)
            if g<width:
                continue
            misses,bad,good=compare(states,(left,right,pages))
            if max(left,right,pages)<=1:
                branch=(((leaf,),()),)*left + (((),(leaf,)),)*right
                shape=((branch,(leaf,)*pages),)
                assert (bad,good)==tuple(profiles(shape,[g])[g][:2])
                independent+=1
            if misses:
                raise AssertionError((g,left,right,pages,bad,good,misses))
            checked+=1
            if left and right:
                mixed+=1
                margin=good-bad if margin is None else min(margin,good-bad)
    print('boxes',checked,'both decorated classes present',mixed,
          'independent comparisons',independent,'minimum mixed base-point margin',margin)


if __name__=='__main__':
    run()
