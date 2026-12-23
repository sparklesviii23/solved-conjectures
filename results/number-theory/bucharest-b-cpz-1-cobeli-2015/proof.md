# B-CPZ-1 — Conjecture 1 of Cobeli–Prunescu–Zaharescu (arXiv:1511.04315): Z-solitons never overlap or touch

**Verdict: PARTIAL.** No counterexample exists in the range we tested. The results below hold:

* **p = 2:** proved for every pair g1 ≠ g2. This is the paper's own claim. We re-derive it from the paper's Theorem 1 in a stronger form: every connected component of {v_2 ≥ 2} contains exactly one first-row cell. We give the exact shape of S(2,g): 3^{g-1} cells and depth 2^{g-1}.
* **Every odd prime p ≤ 47 and every 2 ≤ g ≤ 250:** the following is certified by an exact finite computation. S(p,g) is a finite set. It contains exactly one first-row cell, the cell p^g. So for 2 ≤ g1 < g2 ≤ 250, S(p,g1) and S(p,g2) neither overlap nor touch. The certificate holds under both adjacency notions (brick/hex and square-8) and under both readings of "larger than two" (v_p ≥ 2 and v_p ≥ 3).
* **Strong form for p ≤ 47, first 262144 rows:** in the exact triangle T_{N*}(262144), every component of {v_p ≥ 2} (and of {v_p ≥ 3}) contains exactly one first-row cell. This holds under both adjacencies: 326,652 components, 0 with two or more roots, 0 with no root.
* **Gap:** we have no proof for odd p and all g. Proposition 5 shows that the natural strengthening "S(p,g) contains no other first-row cell, for all g" implies the p-part of the paper's open Conjecture 2 (the western edge of T_{N*} is square-free).

Prior work in this folder: `notes.md`, `sol.c` and `sol_6000.log` (2026-12-14) used the same reading and found single-seed components for p ≤ 23, n ≤ 6000, with verdict OPEN. This file supersedes them; those files are left unchanged.

## 1. Definitions (pinned to the source)

* Z(a,b) = ab / gcd(a,b)². T_{N*} = (t_{j,k}) for j,k ≥ 1, with t_{1,k} = k and t_{j,k} = Z(t_{j-1,k}, t_{j-1,k+1}). This is §2 of the paper; Figure 1 and the west edge W_{N*} = 1,2,3,6,5,15,105,70,1,5,33,55,65,273,1001 are reproduced in `logs/reproduce.txt`.
* **p-tomography at the exponent level.** Write e_{j,k} = v_p(t_{j,k}). Since v_p(Z(a,b)) = |v_p(a) − v_p(b)|, we have e_{1,k} = v_p(k) and e_{j,k} = |e_{j-1,k} − e_{j-1,k+1}|. This is checked against the big-integer matrix in `reproduce.py`. Cell (j,k) depends exactly on the first-row cells k, …, k+j−1. Hence any triangle computed over a finite first-row window is exact.
* **Soliton.** The paper (l.100–106) defines S(p,g), for g ≥ 2, as "the collection of connected cells that starts from p^g and contains only powers of p larger than two". It contrasts this with "the set of cells containing powers of p less than two" (the texture). We take E_t = {(j,k): e_{j,k} ≥ t} with t = 2, and S(p,g) = the connected component of E_2 that contains the first-row cell (1, p^g). We also ran t = 3, for the literal reading "exponent > 2", with g ≥ 3.
* **Adjacency.**
  * **HEX:** the paper's pictures use a brick layout, each row shifted by half a cell. Two cells touch, at an edge or a corner, iff they are one of (j,k±1), (j−1,k), (j−1,k+1), (j+1,k−1), (j+1,k). Check: in a brick wall, corner contact between rows j and j+1 happens only for k' ∈ {k−1,k}. So "touch" equals HEX adjacency.
  * **SQ8:** the 8-neighbourhood of the unshifted matrix. It adds (j−1,k−1) and (j+1,k+1).
* **Reading of Conjecture 1.** Distinct connected components are automatically disjoint and non-adjacent for the adjacency that defines them. So Conjecture 1 with HEX says: **for g1 ≠ g2, the cells (1,p^{g1}) and (1,p^{g2}) lie in different components of E_2.** It also implies that these components are finite (l.105).
  * Sufficient condition: *the component of (1,p^g) contains no other first-row cell.* If that holds for g, then S(p,g) differs from every S(p,g').
  * For SQ8 "touching" we use the SQ8 components. If the SQ8-component of (1,p^g) has one root, no cell of another soliton is SQ8-adjacent to S(p,g).
* **"Starts from p^g" read as descent.** One could instead define S(p,g) as the set of cells reachable from (1,p^g) by child steps inside E_2. By Lemma 1, this is the same set whenever the component has a single root, which is the case in all our certificates.

## 2. Unconditional lemmas (all primes p)

**Lemma 1 (max principle, roots).** We have e_{j,k} ≤ max(e_{j-1,k}, e_{j-1,k+1}). Hence:

* Every cell of E_t in row j ≥ 2 has a parent in E_t. A parent is HEX- and SQ8-adjacent to its child.
* Following such parents upward gives a chain inside E_t, with non-decreasing values, ending at a first-row cell n with v_p(n) ≥ t (a *root*).
* So every component of E_t contains at least one root.
* If a component has exactly one root m, then every cell of it lies in the cone {(j,k): k ≤ m ≤ k+j−1}, and the component equals the set of E_t-descendants of (1,m).

*Proof.* |a−b| ≤ max(a,b) for a,b ≥ 0. The chain of maximal parents stays in the component. If the root is unique, every chain ends at m, and reversing a chain gives child steps from m. ∎

**Lemma 2 (locality; translation invariance; soundness of the certificate).**

(a) Let n be a root with v_p(n) = g. For 0 < |r| < p^g we have v_p(n+r) = v_p(|r|). So the window [n−W, n+W] with W < min(p^g, n) looks the same for every such n. It is also a palindrome, so the triangle over it is mirror-symmetric about the root.

(b) Compute the exact triangle over such a window. Suppose the component C of (1,n) inside the computed region has no cell adjacent to a cell outside that region. Then C is the full component in the infinite matrix. Therefore all roots n with v_p(n) = g have translated copies of the same soliton.

*Proof.* (a) If v_p(r) < g, then v_p(n+r) = v_p(r). (b) C is closed under adjacency inside the region, and no cell of C has a neighbour outside it, so C is closed in the whole matrix. ∎

**Lemma 3 (first slice).** Let p be odd. In rows 1 ≤ j ≤ p, the window [k, k+j−1] contains at most one multiple of p.

* So rows 1..p are the disjoint union of the triangles P2(p, v_p(m)) from the paper's Lemma 2: the Pascal triangle mod 2 grown from each multiple m of p, carrying the weight v_p(m).
* Two such triangles are adjacent only in row p, at the pair of cells (p,m), (p,m+1), which carry the values v_p(m) and v_p(m+p).
* At most one of m and m+p is divisible by p². So inside rows ≤ p, the E_2-cells of different roots are never adjacent.

**Lemma 4 (corner recursion).** Let n be a root with v_p(n) = g, and let W_j = e_{j,1} be the west edge of the p-tomography. Define R_1 = g and R_{j+1} = |R_j − W_j|. For all j < p^g:

* the right corner satisfies e_{j,n} = R_j;
* the left corner satisfies e_{j,n−j+1} = R_j.

*Proof.* e_{j+1,n} = |e_{j,n} − e_{j,n+1}|. Cell (j,n+1) depends on the first-row values v_p(n+1..n+j) = v_p(1..j), so it equals W_j. On the left, cell (j,n−j) depends on v_p(j), …, v_p(1). The apex of the triangle over a sequence equals the apex over the reversed sequence, so that cell also equals W_j. ∎

Checked exactly in `logs/corner.txt` for (3,9), (13,5), (17,4) and (31,6). As long as W ≤ 1, the corners stay in E_2 down to row J_g = max{j: R_i ≥ 2 for all i ≤ j}. The depth D_g of S(p,g) always satisfies D_g ≥ J_g, and D_g = J_g only sometimes: interior cells can go deeper (`logs/corner.txt`).

**Proposition 5 (single-root form ⇒ p-part of Conjecture 2).** Suppose that for every g, S(p,g) contains no first-row cell other than p^g. Then e_{j,1} ≤ 1 for every j: no p² divides a term of the western edge W_{N*}.

*Proof.* Assume not, and let j0 be minimal with W_{j0} ≥ 2. Take g ≥ j0 + 2, so that also p^g > j0.

* By Lemma 4 and W_i ≤ 1 for i < j0, R_i ≥ g − i + 1 ≥ 3 for i ≤ j0.
* So the vertical chain (1,p^g), (2,p^g), …, (j0,p^g) lies in S(p,g). Each cell is a child of the one above.
* The neighbour (j0, p^g + 1) has value W_{j0} ≥ 2, so it is also in S(p,g).
* By Lemma 1, that neighbour has an E_2-ancestor at a root in [p^g+1, p^g+j0]. That root is a second first-row cell of S(p,g), a contradiction. ∎

So the single-root strengthening of Conjecture 1 is at least as hard as the p-part of Conjecture 2 (open in the paper for odd p). Conjecture 1 itself, which only says that the components of the pure powers p^g are pairwise distinct, is not shown to imply Conjecture 2.

## 3. Theorem (p = 2): every component of E_2 has exactly one root, and the exact shape of S(2,g)

This uses the paper's Theorem 1, which it proves. The 2-tomography splits into slices:

* S_0 = row 1, and S_1 = row 2.
* For k ≥ 2, slice S_k consists of rows 2^{k−1}+1 .. 2^k.
* For k ≥ 1, the nonzero cells of S_k are the triangles P2(2^{k−1}, β_n), n ≥ 1, with β_n = 1 + v_2(⌈n/2⌉) (the sequence β(w_1)).
* Triangle n has its apex at (2^{k−1}+1, n·2^{k−1}) and its base at row 2^k, columns ((n−1)2^{k−1}, n2^{k−1}].

Facts we use:

1. **Bases are full.** The bottom row of P2(2^{k−1}, t) is row 2^{k−1}−1 of Pascal's triangle, and all its entries are odd. So the bases tile row 2^k completely.
2. **Triangles in one slice meet only at the base.** Two triangles of the same slice are HEX-adjacent only in the base row. Above the base, triangle n+1's left corner is more than one column right of triangle n's right corner. The nonzero cells of one triangle are connected (every odd Pascal entry has an odd parent).
3. **Which triangles are in E_2.** β_n ≥ 2 iff ⌈n/2⌉ is even, iff n ≡ 3 or 0 (mod 4).
   * So in each slice S_k (k ≥ 1), the E_2-cells form the pairs P_k(i) = triangles {4i−1, 4i}. Their weight is 2 + v_2(i).
   * Consecutive pairs are separated by the weight-1 triangles 4i+1 and 4i+2.
4. **Links between slices.** The top row of S_{k+1} is zero except at the apexes. Apex n' is adjacent only to the last base cell of triangle 2n' of S_k and the first base cell of triangle 2n'+1.
   * The apexes of P_{k+1}(i), namely n' = 4i−1 and 4i, touch triangles {8i−2, 8i−1} and {8i, 8i+1}. Of these, only 8i−1 and 8i, that is P_k(2i), are in E_2.
   * P_k(j) with j odd touches only the apexes 2j−1 and 2j below it, and both have weight 1 + v_2(j) = 1.
   * Between rows 1 and 2: the root (1,4i) touches exactly P_1(i). The cells of row 2 in E_2 touch no other root.

Hence the component of the root 4i, with i = 2^s u and u odd, is

{(1,4i)} ∪ P_1(i) ∪ P_2(i/2) ∪ … ∪ P_{s+1}(u).

It has exactly one root. Its weights decrease g, g−1, …, 2, where g = v_2(4i). It has depth 2^{g−1}, occupies columns [4i − 2^{g−1} + 1, 4i], and has 1 + 2·Σ_{k=1}^{g−1} 3^{k−1} = 3^{g−1} cells.

So for g1 ≠ g2, S(2,g1) and S(2,g2) are different components: they neither overlap nor touch. ∎

The computation agrees: in `logs/full/p2_K262144_thr2_adj0.txt` there are 65536 components, each with one root. S(2,g) has 3^{g−1} cells and depth 2^{g−1} for g = 2..17. The same holds with SQ8 adjacency and with t = 3. The p = 2 SQ8 case is verified numerically only; we did not write a proof for it.

## 4. Computational certificates (odd p)

Code:

* `zscan.c`: exact exponent arithmetic in uint8 and streaming union–find over runs.
  * `full p K t adj` computes the whole triangle T(K).
  * `local p g W t adj` computes the window around p^g, using Lemma 2(a), with W < p^g. A component is marked truncated if it touches the hypotenuse or the left edge of the window.
* `run_local.py` doubles W until S(p,g) is complete.

Cross-checks:

* The C code agrees with an independent numpy/scipy implementation (`comp.py`, `local.py`):
  * on full triangles, p = 2, 3, K = 3000;
  * on 70 local cases (p = 5, 7, 13, 17, 31; g = 2..8; HEX and SQ8), with 0 mismatches (`crosscheck.py`, `logs/crosscheck.txt`).
* The values agree with the big-integer Z-matrix (`reproduce.py`).

**C1 (local, Lemma 2(b) certificate).** For each odd prime p ≤ 47, each t ∈ {2,3}, each adjacency in {HEX, SQ8}, and each max(2,t) ≤ g ≤ 250, the component of (1,p^g) is complete (finite) and has exactly 1 root. Totals: 13,916 certificates, 0 failures, 0 multi-root components anywhere in the windows. Logs: `logs/local_[a-f].{txt,json}`, summary `logs/summary.txt`.

Sizes for HEX, t = 2 (`logs/shape_table.txt`):

* S(p,2) has depth 2^{⌈log₂ p⌉} for every p tested.
* Depth grows roughly linearly in g. Examples:
  * S(3,250): depth 564.
  * S(31,250): depth 2355. The maximum over g ≤ 250 for p = 31 is 2664; the west edge for this Mersenne prime has sparse 1's.
  * S(13,14): 431 cells, depth 52.
  * S(17,14): 457 cells, depth 60.
* The soliton never extends right of its root, and is mirror-symmetric (Lemma 2).

**C2 (full triangle).** For K = 262144, every p ∈ {2,3,5,…,47}, t ∈ {2,3} and both adjacencies (60 runs, `logs/full/`):

* zero_root = 0 and multi_root = 0 (326,652 components in total);
* all complete components with the same root valuation have identical cell count and depth;
* no west-edge cell has v_p ≥ 2.

Together, C1 and C2 give Conjecture 1 for all pairs 2 ≤ g1 < g2 ≤ 250 and every prime p ≤ 47 (p = 2: all g, by §3).

**By-product (paper l.154, Conjecture 2).** `logs/west/` (all 82 primes 53..509) and `logs/full/` (p ≤ 47) show no p² dividing a term of W_{N*} for rows ≤ 262144.

* Every prime with p² ≤ 262144 was checked, which suffices: for p² > j, all first-row exponents in [1,j] are ≤ 1.
* So the first 262144 terms of W_{N*} are square-free.
* The same runs show that for p = 53..509 (HEX, t = 2), each of the 911 components of E_2 in T(262144) has exactly one root.

## 5. Reproduction of the paper's figures and numbers

* Figure 1 and the W_{N*} prefix: exact match (`logs/reproduce.txt`).
* Periods π_p of v_p(T_P): 1, 3, 15, 7, 341, 819, 255, 9709, 31, 127 for p = 2, 3, 5, 7, 11, 13, 17, 19, 31, 127. All match the paper.
* PNGs in `figs/`, rendered in brick layout:
  * `fig3_v2_T129.png` (Figure 3);
  * `fig2_S13_14.png`, `fig2_S17_14.png` (Figure 2): two Sierpinski legs whose weights decrease from 14 to 2, matching the paper's picture qualitatively;
  * `fig5_TP100_p13.png`, `fig5_TP100_p19.png` (Figure 5).

## 6. Failed attempt / proof gap

**Attempted:** a closed form for odd p, starting with g = 2 for all p.

* Linearisation: write a = b + δ_m, where b is the indicator of multiples of p. Then e^a = e^b + S_m (S_m is the Sierpinski mask from m) holds only until two adjacent cells have (S, e^b) configurations (1,0),(0,1) of opposite orientation. Such configurations do occur once the triangles from m and m ± p overlap (rows > p), so the dynamics is genuinely nonlinear.
* For general g, Lemma 4 shows that the soliton boundary is driven by the west edge W_j of the same tomography. Any all-g proof therefore needs control of W_j for all j, which is Conjecture 2 territory (Prop. 5). Interior cells also go deeper than the corners.

**Open gap:** odd p with g > 250, and primes p > 47. No argument covers all g.

## 7. Replay

```
cd 
cc -O3 -march=native -o zscan zscan.c
PY=python
$PY reproduce.py                      # Fig.1, W_N*, exponent recurrence, periods pi_p
./run_full.sh                         # C2: 60 full scans, K=262144 (~7 min on 4 cores)
$PY run_local.py 3,5,7,11,13 250 logs/local_x.json   # C1 (repeat for 17..31, 37..47)
$PY corner.py; $PY summarize.py; $PY figures.py
./run_west.sh                         # Conjecture-2 by-product, primes 53..509
```

The west-edge run (primes 53..509) is finished: 82/82 runs, 0 WEST lines, 0 multi-root or zero-root components.

## 8. Next tests

1. Prove the g = 2 case for all primes p by Lucas-theorem case analysis. In rows ≤ 2^{⌈log₂p⌉}+1, only the three sources m−p, m, m+p matter. This would give Conjecture 1 for all pairs (2, g), all p.
2. Extend C1 beyond g = 250. This needs a uint16 build; the cost is linear in g.
3. Look for an inductive self-similar description for Mersenne primes p = 2^q − 1. Their much deeper solitons suggest a p = 2-like structure.
