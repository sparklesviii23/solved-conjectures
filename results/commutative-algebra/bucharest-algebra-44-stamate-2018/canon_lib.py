import itertools
def canon(pats):
    best=None
    for perm in itertools.permutations('1234'):
        mp=dict(zip('1234',perm)); L=[]
        for pat in pats:
            comps=sorted(''.join(sorted(mp[c] for c in comp)) for comp in pat.split('/'))
            L.append('/'.join(comps))
        k=' '.join(sorted(L))
        if best is None or k<best: best=k
    return best
