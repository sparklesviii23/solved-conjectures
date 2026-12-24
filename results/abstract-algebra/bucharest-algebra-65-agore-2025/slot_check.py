"""Which slots of the brace defect must leave a brace sub to see a defect?
Setting of Theorem 1: L = B1 ⊓ B2, letter types a1 (trivial brace, copy 1), b2 (op brace, copy 2).
'tens' = rep in which the two copies commute (coefficients lie in E_tens = image of B1⊗B2);
'gen'  = generic rep (copies do not commute)."""
import itertools, random
import join_check4 as K
from reflect_check import M, kron
import join_check as J

I2 = J.I2
P = M([[1, 1], [1, 2]]); Pi = M([[2, -1], [-1, 1]])
STDc = [P.dot(m).dot(Pi) for m in J.STD]
gen = {'a1': K.k(J.STD, [I2]*4), 'b2': K.k(STDc, [I2]*4), 'b1': K.TRIV4, 'a2': K.TRIV4}
tens = {'a1': K.STD_L, 'b2': K.STD_R, 'b1': K.TRIV4, 'a2': K.TRIV4}
REPS = {'tens': tens, 'gen': gen}
random.seed(7)
mus = [M([[random.randint(-5, 5) for _ in range(4)] for _ in range(4)]) for _ in range(3)]
letters = [(t, b) for t in ('a1', 'b2') for b in (1, 2, 3)]
names = ['1', 'g', 'x', 'gx']
for ks in itertools.product(REPS, repeat=3):
    hits = []
    for L_ in (2, 3):
        for word in itertools.product(letters, repeat=L_):
            if K.screen(*(REPS[k] for k in ks), list(word), mus):
                hits.append("*".join(f"{names[b]}_{t}" for t, b in word))
    print(ks, len(hits), hits[:4])
