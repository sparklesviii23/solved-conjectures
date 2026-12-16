# Hypothesis: H connected, all hyperedges of size >= 3. Then w2 reachable from w1 iff
#   w2 == w1, or (w1 ^ w2 in span(E), w1 != 0, w2 != ALL)  [ALL = all-ones vector]
# Replay: python3 -I hyp.py SEED TRIALS NMAX
import sys, random
random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
_src = open('brute.py').read().split('stats = {}')[0]
exec('\n'.join(l for l in _src.splitlines() if not l.startswith('random.seed')))
# paper's Theorem 15(a) example: shared vertex 0, e1={0,1,2}, e2={0,3,4}, e3={0,5,6}
E = [0b0000111, 0b0011001, 0b1100001]
w1 = (1 << 3) | (1 << 4); w2 = sum(1 << v for v in range(1, 7))
print('Thm 15(a) example: w2 reachable from w1?', w2 in reach(7, E, w1), '; w1^w2 in span?', (w1 ^ w2) in span(E))
bad = 0; tested = 0
for t in range(TR):
    n = random.randint(3, NM); m = random.randint(1, 7)
    E = []
    for _ in range(m):
        k = random.randint(3, n); E.append(sum(1 << v for v in random.sample(range(n), k)))
    if not connected(n, E): continue
    ALL = (1 << n)-1; Sp = span(E)
    for w1 in range(1 << n):
        R = reach(n, E, w1)
        for s in Sp:
            w2 = w1 ^ s
            pred = (w2 == w1) or (w1 != 0 and w2 != ALL)
            if pred != (w2 in R):
                bad += 1
                if bad <= 5: print('COUNTEREX n', n, 'E', [bin(e)[2:].zfill(n)[::-1] for e in E], 'w1', bin(w1)[2:].zfill(n)[::-1], 'w2', bin(w2)[2:].zfill(n)[::-1], 'reach', w2 in R)
    tested += 1
print('hypergraphs tested', tested, 'mismatches', bad)
