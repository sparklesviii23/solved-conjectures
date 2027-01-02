"""Audit the geometric catalogs by closure under all legal insertions.

This uses direct adjacency lists and BFS, explicit permutation orbits, and
bitsets of occupied leaf subsets. It does not need the certificate values.
"""
from collections import defaultdict
from itertools import combinations, product
from geometry import catalog, mask, permute, signature, sigs
from contacts import completions, get_triples

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def tree():
    # 0..11 leaves, 12..17 parents, 18..20 children, 21 root.
    a = [set() for _ in range(22)]
    for i in range(21):
        j = 12+i//2 if i<18 else 21
        a[i].add(j)
        a[j].add(i)
    return a


def dist(a, i):
    q = [i]
    d = {i:0}
    for v in q:
        for u in a[v]:
            if u not in d:
                d[u] = d[v]+1
                q.append(u)
    return d


def augment(a, e):
    """Add a contact with leaf neighborhood e."""
    assert all(len(a[i])<3 for i in e)
    assert all(dist(a,i)[j]>=5 for i,j in combinations(e,2))
    t = [s.copy() for s in a]
    for i in e:
        t[i].add(len(a))
    t.append(set(e))
    return t


def orbit_index(items, candidates, group):
    # For each representative, insert the entire orbit as bit patterns.
    digit = {e:1<<i for i,e in enumerate(candidates)}
    transform = {e:[digit[tuple(sorted(p[i] for i in e))] for p in group]
                 for e in candidates}
    all_images = set()
    for c in items:
        assert len(set(c)) == len(c)
        images = {sum(y) for y in zip(*(transform[e] for e in c))} if c else {0}
        assert len(group)%len(images) == 0
        assert all_images.isdisjoint(images)
        all_images.update(images)
    assert 0 in all_images
    return digit,all_images


def audit_contacts(group):
    systems = get_triples()
    candidates = list(product(range(4), range(4,8), range(8,12)))
    digit,images = orbit_index([t for t,_,_ in systems],candidates,group)
    total = 0

    def fill(a):
        # Decide the fate of the first vacant leaf incidence.
        i = next((v for v in range(12) if len(a[v])<3),None)
        if i is None:
            yield ()
            return
        d = dist(a,i)
        choices = [(i,)]+[(i,j) for j in range(i+1,12)
                          if len(a[j])<3 and d[j]>=5]
        for e in choices:
            for tail in fill(augment(a,e)):
                yield tuple(sorted((e,)+tail))

    for t,ds,d in systems:
        a = tree()
        for e in t:
            a = augment(a,e)
        dd = [dist(a,i) for i in range(12)]
        assert ds == [len(a[i])-1 for i in range(12)]
        assert d == [[dd[i][j] for j in range(12)] for i in range(12)]
        code = sum(digit[e] for e in t)
        for e in candidates:
            if all(len(a[i])<3 for i in e) and all(dd[i][j]>=5 for i,j in combinations(e,2)):
                assert code+digit[e] in images
        if 5<=len(t)<=7:
            expected = {tuple(sorted(c)) for c in completions(ds,d)}
            assert set(fill(a)) == expected
            total += len(expected)
    assert total == 495
    print(len(images),"labeled triple sets pass orbit closure,",
          total,"completions pass direct slot recursion",flush=True)


def audit_views(group, empty, chords):
    presence = [sum(1<<m for m in range(4096) if m&(1<<i)) for i in range(12)]
    by_sig = [0]*56
    for m in range(4096):
        by_sig[sigs.index(signature(m))] |= 1<<m
    classes = defaultdict(list)
    index = 0
    for m,c in catalog():
        classes[m].append(c)
        s = sigs.index(signature(m))
        if c:
            ix,hist = chords[index]
            assert ix == s
            index += 1
        else:
            hist = empty[s]
        # Bit k represents the occupied subset indexed by integer k.
        free = (1<<4096)-1
        for i in range(12):
            if not m&(1<<i):
                free &= ~presence[i]
        for i,j in c:
            free &= ~(presence[i]&presence[j])
        h = dict(hist)
        assert all((free&b).bit_count()==h.get(i,0) for i,b in enumerate(by_sig))
    assert index == len(chords)
    all_masks = set()
    total = 0
    for m,items in classes.items():
        vertices = [i for i in range(12) if m&(1<<i)]
        maps = [(p,sum(1<<p[i] for i in vertices)) for p in group]
        orbit = {x for _,x in maps}
        assert all_masks.isdisjoint(orbit)
        all_masks.update(orbit)
        stabilizer = [p for p,x in maps if x==m]
        candidates = [e for e in combinations(vertices,2) if e[0]//4!=e[1]//4]
        digit,images = orbit_index(items,candidates,stabilizer)
        total += len(orbit)*len(images)
        for c in items:
            a = tree()
            for i,j in c:
                assert len(a[i])<3 and len(a[j])<3 and dist(a,i)[j]>=6
                a[i].add(j)
                a[j].add(i)
            dd = {i:dist(a,i) for i in vertices}
            code = sum(digit[e] for e in c)
            for i,j in combinations(vertices,2):
                if len(a[i])<3 and len(a[j])<3 and dd[i][j]>=6:
                    assert code+digit[i,j] in images
        if m==4095:
            assert len(images)==1395041
    assert len(all_masks)==4096 and total==11171072
    print(total,"labeled views pass orbit closure and BFS.",
          "All 5195 representatives pass the occupied-mask histogram check.")


def audit_erasure():
    # Build possible transitions by literal inclusion of leaf masks, keeping
    # arm zero distinguished. No sorted matching or binomial counts here.
    import json
    from pathlib import Path
    from interval import transfer
    from collections import Counter
    code = [signature(m)[2] for m in range(16)]
    compatible = defaultdict(set)
    multiplicity = {}
    for after in range(4096):
        j = code[after&15]
        other = tuple(sorted((code[(after>>4)&15],code[after>>8])))
        before = after
        count = Counter()
        while True:
            d = (after&15).bit_count()-(before&15).bit_count()
            if d:
                i = code[before&15]
                if before>>4 == after>>4:
                    count[i] += 1
                changed = after^before
                if max((changed&240).bit_count(),(changed>>8).bit_count())<=2*d:
                    pair = tuple(sorted((code[(before>>4)&15],code[before>>8])))
                    compatible[i,j,other].add(pair)
                    assert multiplicity.setdefault((i,j,'d'),d)==d
            if before==0:
                break
            before = (before-1)&after
        for i,k in count.items():
            assert multiplicity.setdefault((i,j),k)==k
    knots=json.loads(Path(__file__).with_name('interval.json').read_text())
    for _,_,data in knots:
        g={(i,j,(u,w)):v for i,j,u,w,v in data}
        result=[]
        for sig in sigs:
            a = [0]*5
            for ix,k in enumerate(sig):
                pair=sig[:ix]+sig[ix+1:]
                for j in range(6):
                    a[0]+=g.get((k,j,pair),0)
                    if (j,k) not in multiplicity:
                        continue
                    v=max(g.get((j,k,c),0) for c in compatible[j,k,pair])
                    a[multiplicity[j,k,'d']]-=multiplicity[j,k]*v
            result.append(a)
        assert result==transfer(data)
    print("All endpoints pass direct erasure transition checks.",flush=True)


def main():
    from interval import weight_table
    group = list(permute())
    assert len(set(group))==len(group)==3072
    for p in group:
        assert sorted(p)==list(range(12))
        for i,j in combinations(range(12),2):
            for d in (2,4):
                assert (p[i]//d==p[j]//d)==(i//d==j//d)
    audit_erasure()
    audit_contacts(group)
    audit_views(group,*weight_table())


if __name__=="__main__":
    main()
