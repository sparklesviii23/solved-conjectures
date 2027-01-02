"""Cross-check inner transport by literal spin enumeration and polynomial signs."""
from check import (json, Path, sigs, mask, arms, inner, pairs, add, scale,
                   comb, transform)
from geometry import signature


def side(counts):
    return arms.index(tuple(sorted(counts)))


def literal(sig,V):
    A,B = V[:2]
    leaf = mask(sig)
    total = [0]*(len(A)+16)
    for spins in range(1024):
        # Bits 0 to 9 are root, three children, six parents in tree order.
        root = spins & 1
        child = (spins >> 1) & 7
        par = spins >> 4
        if root and child:
            continue
        if any((child >> i) & 1 and (par >> (2*i)) & 3 for i in range(3)):
            continue
        if any((par >> i) & 1 and (leaf >> (2*i)) & 3 for i in range(6)):
            continue
        h = scale(3,A)
        if root:
            h = add(h,scale(-3,B))
        if not (root or child):
            for i in range(3):
                if (par >> (2*i)) & 3:
                    continue
                r = side([((par >> (2*j)) & 3).bit_count()
                          for j in range(3) if j != i])
                s = side([((leaf >> (2*j)) & 3).bit_count()
                          for j in range(2*i,2*i+2)])
                if r != s:
                    k = pairs.index(tuple(sorted((r,s))))
                    h = add(h,scale(1 if r < s else -1,V[2+k]))
        total = add(total,[0]*(spins.bit_count()+leaf.bit_count())+h)
    return total


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    V = json.loads(Path(__file__).with_name("dual.json").read_text())
    for s in sigs:
        assert signature(mask(s)) == s
        assert literal(s,V) == inner(s,V)
    print("All 56 inner polynomials match direct spin enumeration.")
    for L in range(len(V[0])-1,len(V[0])+20):
        for i,row in enumerate(transform(L)):
            for k,v in enumerate(row):
                assert v == sum(comb(i,j)*539**j*500**(L-j)*comb(L-i,k-j)
                                for j in range(max(0,k-L+i),min(i,k)+1))
    print("All transform entries match binomial expansion.")


if __name__ == "__main__":
    main()
