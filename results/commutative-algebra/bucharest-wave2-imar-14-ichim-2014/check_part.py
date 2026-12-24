# Stand-alone checker for an interval-partition certificate (no SAT involved).
# Usage: python -I check_part.py "n generator-hex ..." Q|I k partition_file
#   The ideal I is given by its squarefree generators (hex bitmasks).  Q: poset = squarefree monomials NOT in I
#   (sdepth S/I); I: poset = squarefree monomials in I (sdepth I).  Checks: each line "F G" is an interval with F <= G,
#   |G| >= k, all of [F,G] inside the poset, intervals pairwise disjoint, union = whole poset.
import sys
spec = sys.argv[1].split(); n = int(spec[0]); gens = [int(x, 16) for x in spec[1:]]
mode, k, fn = sys.argv[2], int(sys.argv[3]), sys.argv[4]
inI = lambda T: any(T & g == g for g in gens)
P = set(T for T in range(1 << n) if inI(T) == (mode == "I"))
covered = set(); count = 0
for line in open(fn):
    if line.startswith("#") or not line.strip(): continue
    F, G = (int(x, 16) for x in line.split()); count += 1
    assert F & ~G == 0, "F not below G"
    assert bin(G).count("1") >= k, "top too small"
    d = G & ~F; s = d
    while True:
        x = F | s
        assert x in P, "interval leaves the poset"
        assert x not in covered, "intervals overlap"
        covered.add(x)
        if s == 0: break
        s = (s - 1) & d
assert covered == P, "not a cover"
print("VALID: %d intervals partition the %d elements of the %s poset, all tops >= %d" % (count, len(P), mode, k))
