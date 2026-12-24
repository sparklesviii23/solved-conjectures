# NUMTHEORY-15: no D(n)-quadruple for n ∈ {−4, −3, −1, 3, 5, 8, 12, 20}

Verdict: **PARTIAL.** Status: not peer reviewed.

- **Proved:** the case n = 12 is equivalent to the case n = 3. Every D(12)-quadruple is twice a D(3)-quadruple, and every D(3)-quadruple doubles to a D(12)-quadruple (Theorem 2, Corollary 2b).
- **Proved:** the source's remark that every element of a D(−4)-quadruple is even (Theorem 2). With the source's Theorem 1.4 this gives that there is no D(−4)-quadruple.
- **Proved:** exact 2-adic, 3-adic and 5-adic structure theorems for n = −3, 3, 5, 8, 20 (Theorems 3–6 and 8).
- **Proved:** no congruence argument alone can settle any case n ∈ S (Theorem 7). Each case needs size (archimedean) information, such as linear forms in logarithms.
- **Failed:** the suggested reduction for n = 8. "All elements of a D(8)-quadruple are even" is false at the congruence level. Every D(8)-quadruple would have **at least three odd elements** (Theorem 5), so halving never applies. All-odd D(8)-triples exist, for example {1, 17, 3473}.
- **Evidence:** an exhaustive search finds no D(n)-quadruple with largest element ≤ 10^8, for each n ∈ {−3, 3, 5, 8, 12, 20}. The "regular" fourth elements of all those triples, of any size, were also tested. Every rare triple that a quadruple must contain was tested against every fourth element ≤ 10^18. See the Evidence section.
- **Open (GAP):** the cases n = −3, 3, 5, 8, 20 are still open, and so is n = 12, since it is equivalent to n = 3.

## 1. Source, definitions and quantifiers

The source is Bonciocat–Cipu–Mignotte, *There is no Diophantine D(−1)-quadruple*, arXiv:2010.09200 (local text `source paper 2010.09200.txt`, lines 41–43, 66–73 and 196–199).

The definition, copied from the source: "Let m ≥ 2 and n be integers. A set of m positive integers is called Diophantine D(n)–m–set if the product of any two distinct elements increased by n is a perfect square." The source assumes n ≠ 0.

So a D(n)-quadruple is a set {a, b, c, d} of four **distinct positive** integers with xy + n = □ for each of the 6 pairs x ≠ y.

- The source does not say whether 0 counts as a perfect square. This matters only for n < 0, for example 1·3 − 3 = 0.
- Every proof below allows 0 as a square. Excluding 0 only removes sets, so all theorems hold under either reading.
- The search counts 0 as a square, so it searches a superset.

The conjecture, as stated in the source: "Conjecture. There exists no D(n)–quadruple for n ∈ {−4, −3, −1, 3, 5, 8, 12, 20}." Write S for this set.

The source says the following about the cases:

- For n ≡ 2 (mod 4) there is no D(n)-quadruple. The source cites several papers for this.
- For n ≢ 2 (mod 4) with n ∉ S, Dujella showed that at least one D(n)-quadruple exists.
- Theorem 1.4 of the source: there is no D(−1)-quadruple.
- "Since, by [9, Remark 3], all elements of a D(−4)–quadruple are even", Theorem 1.4 gives Theorem 1.5: there is no D(−4)-quadruple.
- The source says nothing more about n = −3, 3, 5, 8, 12 or 20.

### Notation and residue facts

v₂ is the 2-adic valuation and □ means a perfect square. The proofs use only these facts:

- Squares mod 4 are {0, 1}.
- Squares mod 8 are {0, 1, 4}, and every odd square is ≡ 1 (mod 8).
- Squares mod 16 are {0, 1, 4, 9}.
- An even square is ≡ 0 (mod 4).
- A square ≡ 4 (mod 16) is (2y)² with y odd.
- Squares mod 3 are {0, 1}, and squares mod 5 are {0, 1, 4}.
- If p | x², then p² | x².

All congruence statements were also checked by exhaustive residue enumeration (`local_check.py`, see the Evidence section).

## 2. Theorems and proofs

### Theorem 1 (n ≡ 2 mod 4; classical)

If n ≡ 2 (mod 4), no D(n)-quadruple exists.

*Proof.* Suppose xy + n = □. Squares mod 4 are 0 or 1, so xy ≡ −n or 1 − n, that is xy ≡ 2 or 3 (mod 4). In particular xy ≢ 0 and xy ≢ 1 (mod 4).

- If two elements were even, their product would be ≡ 0 (mod 4). So a quadruple has at most one even element, and at least three odd ones.
- Three odd elements lie in the two classes 1 and 3 mod 4, so two of them are congruent mod 4. Their product is ≡ 1 (mod 4), which is excluded. ∎

### Lemma 2.1 (n ≡ 4 mod 8)

Let n ≡ 4 (mod 8) and let A be a D(n)-set.

- (i) A has at most two odd elements.
- (ii) If a ∈ A is odd and b ∈ A is even, then 4 | b.

*Proof.*

(i) For odd a, b the number ab + n is odd, so ab + n ≡ 1 (mod 8). Hence ab ≡ 1 − 4 ≡ 5 (mod 8). Suppose a, b, c are three odd elements. Then (abc)² = (ab)(bc)(ca) ≡ 5³ ≡ 5 (mod 8). But (abc)² is an odd square, so it is ≡ 1 (mod 8). This is a contradiction.

(ii) The number ab + n is even, so it is ≡ 0 (mod 4). Hence ab ≡ −n ≡ 0 (mod 4). Since a is odd, 4 | b. ∎

### Theorem 2 (n ≡ 12 mod 16: all elements even, and halving is a bijection)

Let n ≡ 12 (mod 16) and m = n/4, so m ≡ 3 (mod 4).

- (a) Every element of every D(n)-quadruple is even.
- (b) The map A ↦ A/2 is a bijection from D(n)-quadruples onto D(m)-quadruples. Its inverse is B ↦ 2B.

*Proof.*

(a) Suppose a D(n)-quadruple has an odd element. By Lemma 2.1(i) it has at least two even elements b, c. By Lemma 2.1(ii) both are divisible by 4. Then bc ≡ 0 (mod 16), so bc + n ≡ 12 (mod 16), which is not a square mod 16. This is a contradiction.

(b) Let A be a D(n)-quadruple. By (a), A = 2B with B a set of four distinct positive integers. For a = 2a′ and b = 2b′ in A, we have 4a′b′ + n = x². Then x² ≡ 0 (mod 4), so x is even, and a′b′ + m = (x/2)². So B is a D(m)-quadruple.

Conversely, let B be a D(m)-quadruple. For a′, b′ ∈ B with a′b′ + m = y², we get (2a′)(2b′) + n = (2y)². So 2B is a D(n)-quadruple. ∎

The same proof applies to D(n)-m-sets with m ≥ 4, because every 4-subset is a quadruple.

**Corollary 2a (n = −4).** All elements of a D(−4)-quadruple are even, and D(−4)-quadruples correspond exactly to D(−1)-quadruples. This proves the claim the source takes from [9, Remark 3]. With the source's Theorem 1.4 it gives: there is no D(−4)-quadruple.

**Corollary 2b (n = 12).** A D(12)-quadruple exists **if and only if** a D(3)-quadruple exists. So the cases n = 12 and n = 3 of the conjecture are equivalent.

### Theorem 3 (n ≡ 5 mod 8; covers n = −3 and n = 5)

If n ≡ 5 (mod 8), every element of a D(n)-quadruple is ≡ 2 (mod 4).

*Proof.* There are three kinds of pair.

- **Both odd.** ab + n is even, so it is ≡ 0 (mod 4). Hence ab ≡ −5 ≡ 3 (mod 4), so a ≢ b (mod 4). Odd numbers lie in two classes mod 4, so there are at most two odd elements.
- **a odd, b even.** ab + n is odd, so it is ≡ 1 (mod 8). Hence ab ≡ 1 − 5 ≡ 4 (mod 8), so v₂(b) = 2.
- **Both even.** ab + n is odd, so ab ≡ 4 (mod 8). Hence v₂(a) + v₂(b) = 2, and since both are ≥ 1, v₂(a) = v₂(b) = 1.

Now suppose an odd element exists. By the mixed case every even element has v₂ = 2. By the both-even case, two even elements would both have v₂ = 1, so there is at most one even element. Then there are at least three odd elements, which contradicts the first case.

So all four elements are even. Applying the both-even case to each pair gives v₂ = 1 for every element. ∎

Consequence: write a D(−3)- or D(5)-quadruple as {2a′, 2b′, 2c′, 2d′} with a′, b′, c′, d′ odd. Then 4a′b′ + n = □ for each pair.

### Theorem 4 (n ≡ 3 mod 8; covers n = 3, hence n = 12)

If n ≡ 3 (mod 8), a D(n)-quadruple has at most one even element, and that element is ≡ 2 (mod 4). The odd elements, of which there are at least three, are pairwise congruent mod 4.

*Proof.*

- **Both even.** ab + n ≡ 3 (mod 4), which is not a square.
- **a odd, b even.** ab + n is odd, so ab ≡ 1 − 3 ≡ 6 (mod 8), and v₂(b) = 1.
- **Both odd.** ab + n is even, so ab ≡ −3 ≡ 1 (mod 4), and a ≡ b (mod 4). ∎

By Corollary 2b, a D(12)-quadruple has at least three elements ≡ 2 (mod 4), pairwise congruent mod 8, and at most one element ≡ 4 (mod 8).

### Theorem 5 (n ≡ 8 mod 16; covers n = 8): the halving reduction never applies

Let n ≡ 8 (mod 16), with m = n/4 ≡ 2 (mod 4). Then every D(n)-quadruple has:

- at least three odd elements, pairwise congruent mod 8;
- at most one even element, and that element has v₂ ∈ {2, 3}.

In particular, no D(8)-quadruple has all elements even.

*Proof.*

(a) **Both even.** ab + n ≡ 0 (mod 4), so ab + n = x² with x even. Write a = 2a′, b = 2b′. Then a′b′ + m = (x/2)². As in Theorem 1, this gives a′b′ ≡ 2 or 3 (mod 4). So a′ and b′ are not both even; that is, a and b are not both ≡ 0 (mod 4).

(b) **a odd, b even.** ab + n is even, so 4 | ab and 4 | b. Write b = 4b″. Then ab + n = 4(ab″ + m), so ab″ + m = □. Hence ab″ ≡ 2 or 3 (mod 4), so v₂(b″) ≤ 1 and v₂(b) ∈ {2, 3}.

(c) **All four even is impossible.** By (a), halving would give a D(m)-quadruple with m ≡ 2 (mod 4), which Theorem 1 rules out.

So there is an odd element a. By (b), any even element is ≡ 0 (mod 4). By (a), two such elements cannot coexist. So there is at most one even element and at least three odd ones.

(d) **Both odd.** ab + n is an odd square, so ab ≡ 1 − 8 ≡ 1 (mod 8). Since a² ≡ 1 (mod 8), b ≡ a (mod 8). ∎

Theorem 5 answers the suggested n = 8 attack in the negative. The halving reduction to D(2) never applies. A D(8)-quadruple, if one exists, must contain an all-odd D(8)-triple.

Such triples exist but are rare. There are 17 with largest element ≤ 2·10^5, the smallest being {1, 17, 3473}: 1·17 + 8 = 5², 1·3473 + 8 = 59², 17·3473 + 8 = 243². For counts up to 10^8, see the Evidence section.

By Theorem 7, no congruence argument can exclude four odd elements: four distinct integers ≡ 1 (mod M) are a D(8)-quadruple mod M, for every M.

### Theorem 6 (n = 20)

Every D(20)-quadruple has at most two odd elements, and every even element is ≡ 4 (mod 8). The halving relation with D(5) is as follows.

- If all four elements are even, halving gives a D(5)-quadruple.
- Doubling any D(5)-quadruple gives a D(20)-quadruple.
- Hence a D(5)-quadruple gives a D(20)-quadruple. A D(20)-quadruple gives either a D(5)-quadruple or a D(20)-quadruple with exactly one or two odd elements.

*Proof.* We have 20 ≡ 4 (mod 8). Lemma 2.1(i) gives at most two odd elements.

**Some element a is odd.** There are at least two even elements, and by Lemma 2.1(ii) they are all ≡ 0 (mod 4). Take two of them, b and c. Then bc ≡ 0 (mod 16), so bc + 20 ≡ 4 (mod 16). So bc + 20 = (2y)² with y odd, and bc/4 + 5 = y² ≡ 1 (mod 8). Hence bc/4 ≡ 4 (mod 8) and v₂(bc) = 4. Since v₂(b), v₂(c) ≥ 2, both equal 2. Every even element has a second even partner, so every even element is ≡ 4 (mod 8).

**All four elements even.** Halving gives a D(5)-quadruple, as in Theorem 2(b): x² ≡ 0 (mod 4) forces x even. By Theorem 3 its elements are ≡ 2 (mod 4), so the original elements are ≡ 4 (mod 8). Doubling is clear. ∎

Further constraints, from the same computations:

- An odd element a and an even element 4b′ satisfy ab′ ≡ 3 (mod 4).
- With one odd element, {2b′, 2c′, 2d′} is a D(5)-triple.

**GAP:** quadruples with one or two odd elements are not excluded. They are not excluded mod 2^k for any k: for example a = 11 with b′, c′, d′ ≡ 1 (mod 2^K). So the converse "D(20) ⇒ D(5)" is **not** proved.

### Theorem 7 (no congruence obstruction for any n ≢ 2 mod 4)

Let n ≢ 2 (mod 4) and M ≥ 1. Then there are four distinct positive integers a₁, …, a₄ with a_i a_j + n ≡ □ (mod M) for all i < j.

Consequently, for every n ∈ S, no finite set of congruence conditions proves the conjecture. A proof must use size information, as the source does for n = −1 with linear forms in logarithms. Theorem 1 shows that for n ≡ 2 (mod 4) a congruence proof does exist.

*Proof.* Write n = v² − u² with integers u, v ≥ 0:

- for n odd, take u = |n − 1|/2 and v = |n + 1|/2;
- for n = 4k, take u = |k − 1| and v = |k + 1|.

Put a_i = u + iM for i = 1, …, 4. These are distinct and positive, and a_i a_j + n ≡ u² + n = v² (mod M). ∎

Values of u used for S: −4: u = 2; −3: 2; −1: 1; 3: 1; 5: 2; 8: 1; 12: 2; 20: 4.

### Theorem 8 (3-adic and 5-adic structure)

(a) **n ∈ {−3, 3, 12}** (3 ∥ n).

- At most one element is divisible by 3, and it is not divisible by 9.
- The elements prime to 3 are pairwise congruent mod 3.

*Proof.* Suppose 3 | a and b is another element. Then 3 | ab + n = □, so 9 | ab + n. If 9 | ab, then ab + n ≡ n ≢ 0 (mod 9), a contradiction. So v₃(ab) = 1, which gives v₃(a) = 1 and 3 ∤ b. For a, b prime to 3: ab + n ≡ ab (mod 3) must be 0 or 1, so ab ≡ 1 and a ≡ b (mod 3). ∎

(b) **n ∈ {5, 8, 20}** (n ≡ 2 mod 3). No element is divisible by 3.

*Proof.* If 3 | a, then ab + n ≡ 2 (mod 3), which is not a square. ∎

(c) **n ∈ {5, 20}** (5 ∥ n).

- At most one element is divisible by 5, and it is not divisible by 25.
- For any two elements a, b prime to 5, a ≡ ±b (mod 5).

*Proof.* The first part is the same argument as (a), with 5 in place of 3. For a, b prime to 5: ab ≡ ±1 (mod 5), because squares mod 5 are {0, 1, 4}. Since a² ≡ ±1, we get b ≡ ±a⁻¹ ≡ ±a. ∎

## 3. Status of each open case after this work

- **n = −3** — all elements ≡ 2 (mod 4) (Th. 3); at most one divisible by 3, with v₃ = 1 (Th. 8a). **OPEN (GAP)**
- **n = 3** — at most one even element, which is ≡ 2 (mod 4); at least three odd elements, ≡ mod 4 (Th. 4); Th. 8a. **OPEN (GAP)**
- **n = 5** — all elements ≡ 2 (mod 4) (Th. 3); 3 divides no element; at most one divisible by 5 (Th. 8). **OPEN (GAP)**
- **n = 8** — at least three odd elements, ≡ mod 8; at most one even element, with v₂ ∈ {2, 3}; never all even (Th. 5). **OPEN (GAP).** The suggested reduction is refuted.
- **n = 12** — **equivalent to n = 3** (Cor. 2b). **OPEN**, equivalent to n = 3.
- **n = 20** — at most two odd elements; even elements ≡ 4 (mod 8); D(5) ⇒ D(20) (Th. 6). **OPEN (GAP).** D(20) ⇒ D(5) is not proved.
- **n = −4** — all elements even, equivalent to n = −1 (Cor. 2a). **Settled**, by the source's Theorem 1.4.

**GAP (main).** No proof is given that D(n)-quadruples do not exist for n ∈ {−3, 3, 5, 8, 20}. By Theorem 7 any such proof needs non-congruence input: gap principles, linear forms in logarithms and a reduction step, as in the source for n = −1. The searches below are evidence only.

## 4. Evidence (computations)

The search code is in this folder. All computations ran on one core.

### Checks of the code

1. **`local_check.py` → `local_check_log.txt`.** Exhaustive enumeration of "quadruples mod M": multisets of 4 residues mod M with a_i a_j + n a square mod M. It used M = 64 for the 2-adic claims and M = 27 and 25 for the 3-adic and 5-adic claims, and covers each class of n in Theorems 1–6 and 8 plus extra n of the same classes. It confirms every congruence statement, with 0 violations; for n ≡ 2 (mod 4) it finds no quadruples mod 64. It also checks the identities of Theorem 7. These checks verify the proofs; they do not replace them. Every proof above is complete without them.
2. **`dquad.c`** searches by sieve and factorisation of x² − n for x ≤ N. It lists every pair a < b ≤ N with ab + n = x², then every 3-clique and 4-clique.
   - Checked against a naive search (`brute_check.py` → `brute_check_log.txt`): identical pair, triple and quadruple counts for N = 1500 and n ∈ {−3, 3, 5, 8, 12, 20, 1, −1, 4, −12, 7}.
   - Control quadruples found: n = 1: {1, 3, 8, 120}; n = −12: {1, 12, 28, 76}; n = 7: {1, 18, 29, 93}.

### Search up to 10^8 (`search_ext_1e8_log.txt`)

No D(n)-quadruple has largest element ≤ 10^8. The "regular" fourth element d = a + b + c + 2(abc ± rst)/n was tested for every triple found, with any size of d (GMP); this also gave no quadruple. The table counts triples by their number of odd elements (0 / 1 / 2 / 3).

- **n = −3:** 73,510,452 pairs; 36,755,627 triples, split 9,188,989 / 0 / 27,566,638 / 0. 0 regular candidates.* 0 quadruples ≤ 10^8.
- **n = 3:** 46,223,468 pairs; 23,112,066 triples, split 0 / 0 / 23,111,971 / **95**. 17,334,925 regular candidates, 0 work. 0 quadruples ≤ 10^8.
- **n = 5:** 52,331,443 pairs; 26,166,062 triples, split 6,541,590 / 0 / 19,624,472 / 0. 13,083,523 regular candidates, 0 work. 0 quadruples ≤ 10^8.
- **n = 8:** 56,831,414 pairs; 28,416,293 triples, split 9,472,006 / 0 / 18,944,196 / **91**. 28,416,790 regular candidates, 0 work. 0 quadruples ≤ 10^8.
- **n = 12:** 69,335,224 pairs; 34,668,183 triples, split 11,556,138 / 0 / 23,112,045 / 0. 26,002,294 regular candidates, 0 work. 0 quadruples ≤ 10^8.
- **n = 20:** 65,414,034 pairs; 32,707,837 triples, split 13,083,098 / **197** / 19,624,542 / 0. 16,355,439 regular candidates, 0 work. 0 quadruples ≤ 10^8.

\*For n < 0 the regular d is never a new positive integer here. d₊ < 0, and d₋ is small. So for n = −3 only the plain search counts.

The parity counts agree with the theorems:

- For n = 3, no triple has 2 or more even elements.
- For n = 8, no triple has two even elements together with an odd one.
- For n = 20, no triple has three odd elements.

A first run without the extension test gives the same pair, triple and quadruple counts (`search_1e8_log.txt`).

### Rare triples, every fourth element d ≤ 10^18 (`ext.c` → `ext_rare_log.txt`)

By Theorems 4 and 5, every D(3)- or D(8)-quadruple contains an **all-odd** triple. By Theorem 6, every D(20)-quadruple with an odd element contains a triple with **exactly one odd** element. These triple types are rare.

- For n = 3: 95 all-odd triples with max ≤ 10^8, in `odd_triples_n3_1e8.txt`.
- For n = 8: 91, in `odd_triples_n8_1e8.txt`.
- For n = 20: 197 one-odd triples, in `onodd_triples_n20_1e8.txt`.

For each of these triples, **every** d ≤ 10^18 with all three products + n square was searched. For the largest element e, the program takes all roots z of z² ≡ n (mod e) and every z with (z² − n)/e ≤ 10^18, then tests the other two products exactly. The checker finds the controls {1,3,8,120} and {1,8,15,528} (n = 1), {1,12,28,76} (n = −12) and {1,18,29,93} (n = 7).

Result: **no extension** for any of the 95 + 91 + 197 triples.

Hence:

- There is no D(3)- or D(8)-quadruple that contains an all-odd triple with entries ≤ 10^8 and has its fourth element ≤ 10^18. The same holds for D(12), by Corollary 2b, with entries doubled.
- There is no D(20)-quadruple with an odd element in the same range, using a one-odd triple.

This is evidence only.

## 5. Replay

```
cd .
clang -O3 -I/opt/homebrew/include -o dquad dquad.c /opt/homebrew/lib/libgmp.a
PY=python3
$PY -I local_check.py   > local_check_log.txt      # < 1 s; residue proofs of Th. 1-8 congruences
$PY -I brute_check.py 1500 > brute_check_log.txt   # dquad vs naive, 11 values of n
for n in -3 3 5 8 12 20; do ./dquad $n 100000000 | grep -v '^T'; done > search_ext_1e8_log.txt   # ~ 8 min, 1 core
clang -O3 -o ext ext.c
./dquad 3 100000000 100000000 | awk '$1=="T" && ($2%2)&&($3%2)&&($4%2)' > odd_triples_n3_1e8.txt      # ~3 min each
./dquad 8 100000000 100000000 | awk '$1=="T" && ($2%2)&&($3%2)&&($4%2)' > odd_triples_n8_1e8.txt
./dquad 20 100000000 100000000 | awk '$1=="T" && (($2%2)+($3%2)+($4%2))==1' > onodd_triples_n20_1e8.txt
for n in 3 8 20; do f=$(ls *_n${n}_1e8.txt); ./ext $n 1000000000000000000 $f | tail -1; done > ext_rare_log.txt     # ~3 min
```

## 6. Handoff

- **Goal:** settle the open cases n ∈ {−3, 3, 5, 8, 12, 20} of Dujella's conjecture as restated in arXiv:2010.09200.
- **Assumptions:** the definition of the source (sets of distinct positive integers); 0 may count as a square, which changes no theorem.
- **Result:**
  - D(12) ⇔ D(3), proved.
  - All elements of a D(−4)-quadruple are even, proved; this gives "no D(−4)-quadruple" via the source.
  - Parity, 3-adic and 5-adic structure for the other n, proved.
  - No congruence proof is possible for any n ∈ S, proved.
  - The n = 8 halving reduction is impossible: at least three odd elements are forced.
  - D(5) ⇒ D(20), proved.
  - No quadruple exists with max ≤ 10^8; no regular extension of any such triple works; no rare triple (max ≤ 10^8) extends with d ≤ 10^18.
- **Failed attempts:**
  1. "All elements of a D(8)-quadruple are even", then reduce to D(2). Theorem 5 shows the opposite.
  2. Reducing D(20) to D(5) by parity. Patterns with one or two odd elements survive every 2-adic test.
  3. Mod-3/5/8/16 obstructions for n = ±3, 5. Theorem 7 rules out every such argument.
- **Evidence:**
  - `ext_rare_log.txt` and the three `*_triples_*_1e8.txt` files
  - `search_ext_1e8_log.txt`, `search_1e8_log.txt` (first run, same counts)
  - `local_check_log.txt`, `brute_check_log.txt`
  - scripts `dquad.c`, `ext.c`, `local_check.py`, `brute_check.py`
- **Replay:** see section 5.
- **Next tests:**
  1. For n = 8, every quadruple contains an all-odd triple. Study all-odd D(8)-triples: classify them, or find a gap principle for them. Then solve the Pell systems attached to all-odd triples with small elements, to push past regular extensions.
  2. For n = 3, which also settles n = 12, adapt the method of the source for n = −1. The D(3) structure, with at least three odd elements ≡ mod 4, resembles D(−1), where at least three odd elements are forced too.
  3. For n = 20, exclude the one- and two-odd patterns by an argument relating them to the D(5)-triple {2b′, 2c′, 2d′}.
