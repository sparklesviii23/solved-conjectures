# D = Alexander dual of G = P_{a_1} * ... * P_{a_r} (G: at most one vertex from each block); prints "n facet_hex ...".
# I_D = product of squarefree Veronese ideals I_{a_i, a_i - 1} on the blocks.  Usage: python -I joindual.py a1 ... ar
import sys
a = [int(x) for x in sys.argv[1:]]; n = sum(a); full = (1 << n) - 1
blocks = []; s = 0
for ai in a: blocks.append(((1 << ai) - 1) << s); s += ai
inG = lambda T: all(bin(T & B).count("1") <= 1 for B in blocks)
D = [full & ~T for T in range(1 << n) if not inG(T)]
Ds = set(D)
fac = [T for T in D if not any((T | 1 << v) in Ds for v in range(n) if not T >> v & 1)]
print(n, " ".join("%x" % f for f in fac))
