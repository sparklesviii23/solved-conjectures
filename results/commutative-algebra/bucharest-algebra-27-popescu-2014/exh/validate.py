# Cross-check of the combinatorial depth (hdepth eval) against Singular's depth of
# modulo(I,J) in characteristic 0 and 2 on random squarefree pairs J in I.
# usage: python -I validate.py SEED COUNT  -> writes val_in.txt and val.sing
import itertools, random, sys
random.seed(int(sys.argv[1])); T = int(sys.argv[2])
ein, sing = [], []
for t in range(T):
    n = random.randint(3, 6)
    d = random.randint(1, 3)
    if d > n - 1: d = 1
    allm = [sum(1 << v for v in c) for c in itertools.combinations(range(n), d)]
    fs = random.sample(allm, random.randint(1, min(len(allm), 6)))
    # optionally one generator of higher degree not divisible by an f
    def inI(m): return any(f & m == f for f in fs)
    if random.random() < 0.3:
        cand = [m for m in range(1 << n) if bin(m).count('1') > d and not inI(m)]
        if cand: fs.append(random.choice(cand))
    above = [m for m in range(1 << n) if inI(m) and m not in fs]
    js = random.sample(above, min(len(above), random.randint(0, 5)))
    # skip if J contains a generator of I (then I/J could still be nonzero; keep anyway)
    ein.append(f"{n} {','.join(map(str, fs))} ; {','.join(map(str, js))}")
    mon = lambda m: '*'.join(f'x({v+1})' for v in range(n) if m >> v & 1)
    Is = ','.join(mon(f) for f in fs); Js = ','.join(mon(m) for m in js) if js else '0'
    for ch in (0, 2):
        sing.append(f'ring r=({ch}),(x(1..{n})),dp; ideal I={Is}; ideal J={Js}; J=J+0; '
                    f'if (size(reduce(I,std(J)))>0) {{ module M=modulo(I,J); print("D "+string(depth(M))); }} '
                    f'else {{ print("D 99"); }} kill r;')
sing.append('quit;')
open('val_in.txt', 'w').write('\n'.join(ein) + '\n')
open('val.sing', 'w').write('LIB "homolog.lib";\n' + '\n'.join(sing) + '\n')
