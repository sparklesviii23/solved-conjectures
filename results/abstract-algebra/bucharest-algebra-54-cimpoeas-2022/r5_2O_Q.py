# r5_2O_Q.py : Q-level test for Q = 2.S4^- (proof_r5.md, Theorem 3.3). Reads r5_2O_Q.txt.
# For each residue class of p mod 24 the line-stabilizer family L consists of the cyclic subgroups whose
# order divides p-1; T = {Ind_C^Q delta : C in L, delta in Lin(C)}. Prints the atoms of M_T, whether M_T
# is free, and the largest atom length (Lemma 3.2: M_lambda not free if M_T is not free or has an atom
# of length > 4).
import sys
sys.path.insert(0, '.')
from r5_monoid import Monoid, is_free
D = None; rows = []
for line in open('r5_2O_Q.txt'):
    t = line.split()
    if t[0] == 'D': D = eval(line[2:])
    if t[0] == 'C':
        n = int(t[1]); vec = tuple(eval(line.split(None, 3)[3])); rows.append((n, vec))
print('degrees', D, 'sum', sum(D))
for res, allowed in [(1, {1, 2, 3, 4, 6, 8}), (17, {1, 2, 4, 8}), (7, {1, 2, 3, 6}), (23, {1, 2})]:
    T = [v for n, v in rows if n in allowed]
    M = Monoid(T); A = M.atoms()
    print('p = %2d mod 24: |T| = %d, atoms = %d, free = %s, max atom length = %d' %
          (res, len(set(T)), len(A), is_free(A), max(sum(a) for a in A)))
    for a in A: print('   ', a, sum(a))
