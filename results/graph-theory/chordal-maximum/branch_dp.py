"""Exact residual maxima for any specified rooted 2-tree and virtual return gap."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import inf

from branch_profiles import width

# A summary is (intrinsic distance left to right, distance right to left).
# The edge itself fixes one entry at 1; the other may be infinite.
@lru_cache(None)
def summaries(shape):
    result=[]
    for reverse in (False,True):
        minima={inf}
        for left,right in shape:
            lengths={child_return(a,b,reverse) for a,b in product(summaries(left),summaries(right))}
            minima={min(d,e) for d,e in product(minima,lengths)}
        result.extend((d,1) if reverse else (1,d) for d in minima)
    return tuple(result)


def child_return(a,b,reverse):
    return a[0]+b[0] if reverse else b[1]+a[1]


@lru_cache(None)
def choices(left,right,summary):
    reverse=summary[1]==1
    target=summary[0] if reverse else summary[1]
    return [(a,b,child_return(a,b,reverse)==target and target!=inf)
            for a,b in product(summaries(left),summaries(right))
            if child_return(a,b,reverse)>=target]


def max_assign(table,key,value):
    if value>table.get(key,-1):
        table[key]=value


def combine(first,second):
    result={}
    for (met,bad),value in first.items():
        for (hit,deficit),extra in second.items():
            max_assign(result,(met or hit,bad or deficit),value+extra)
    return result


@lru_cache(None)
def best(shape,summary,start_left,start_right,left_end,right_end):
    """Return (attached, deficient) maxima, with -1 for an impossible class."""
    need=inf not in summary
    prefix={(False,False):0}
    for (left,right),copies in Counter(shape).items():
        child={}
        for a,b,hit in choices(left,right,summary):
            entry=min(start_left+a[0],start_right+b[1])
            exit=min(a[1]+left_end,b[0]+right_end)
            score=sum(k+1 for k in (entry,exit) if k!=inf)
            missing=entry==inf or exit==inf
            left_scores=best(left,a,start_left,entry,left_end,exit)
            right_scores=best(right,b,entry,start_right,exit,right_end)
            for i,j in product(range(2),repeat=2):
                if left_scores[i]>=0 and right_scores[j]>=0:
                    max_assign(child,(hit,missing or i or j),score+left_scores[i]+right_scores[j])
        while copies:
            if copies&1:
                prefix=combine(prefix,child)
            copies//=2
            if copies:
                child=combine(child,child)
    return tuple(prefix.get((need,bad),-1) for bad in (False,True))


def solve(shape,g):
    assert g>=width(shape)
    rows=[best(shape,s,0,g,g,0) for s in summaries(shape) if s[1]==1 and s[0]>=g]
    return tuple(max(row[i] for row in rows) for i in (0,1))


def clear_states():
    best.cache_clear()
    choices.cache_clear()
    summaries.cache_clear()


if __name__=='__main__':
    from branch_profiles import profiles
    from rooted_books import shapes
    comparisons=0
    for t in range(1,5):
        for shape in shapes(t):
            for g in (width(shape),width(shape)+1):
                good,bad=solve(shape,g)
                old_bad,old_good,_=profiles(shape,[g])[g]
                assert (good,bad)==(old_good,old_bad)
                comparisons+=1
    print('exact full-orientation comparisons',comparisons)
