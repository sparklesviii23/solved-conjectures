# Audit notes: unrestricted qutrit bound 19/25 (section agent "qutrit1925")

Section: `paper/sections/50-qutrit-1925.tex` (label `sec:qutrit-1925`).
Table: `paper/tables/qutrit1925-charges.tex` (label `tab:qutrit1925-charges`), input from the section by `\input{tables/qutrit1925-charges.tex}`.
Logs and helper scripts: `replay/agent-logs/qutrit1925/` (logs `*.log`, scripts in `tools/`).
Sources: TRY = `research/hesse-n22/workspace/try` at `a8257b9`: `qutrit-three-quarters/{Result.md,Above.md,Search.md,replay.py,audit.py,export.py}`, `qutrit-beyond755/{Result.md,affine_check.py}`, `qutrit-four-kernels/verifyk.py` and its imports.

## 1. Results and their status

| Claim | Label | Status | Evidence |
|---|---|---|---|
| v_3 >= 19/25, i.e. (19/25)E_a + (2/25)tr(E_a) I in Sim_3 for every finite E | `thm:qutrit-1925` | computer-assisted (exact) | `replay.py v760.gz 19/25`, net 14837787123729201/19703248369745920, exit 0 |
| v_3 >= 3/4 | `thm:qutrit-34` | computer-assisted (exact), separate certificate | `replay.py three-quarters.gz 3/4`, net 662726296582250139/22517998136852480 |
| v_3 >= 151/200 | `thm:qutrit-151` | computer-assisted (exact), separate certificate | `replay.py v755.gz 151/200`, net 211971359341989283090371/19386420135960405606400 |
| milestones 141/200, 7/10, 35401/50000, 143/200, 18/25, 29/40, 147/200, 59/80, 37/50, 149/200, 3/4, 151/200 | `cor:qutrit-milestones` | follows from `thm:qutrit-1925` by `lem:mono` | explicitly marked as NOT replacing the #89 proofs (`rem:q1925-milestones`) |
| certificate criterion: structural checks + net > 0 imply the bound | `thm:q1925-criterion` | written proof | Sections slots .. conclusion |
| alternative 19/25 certificate with free pair term | `prop:q1925-affine` | computer-assisted (exact), optional | `affine_check.py affine760.gz 19/25`, net 1137500628808064973/1379227385882214400 |

All four nets match the source logs (`standalone750.log`, `standalone755.log`, `standalone760.log`, `affine760.log`) exactly. The identities D_3 = sum of the ten triple charges and 84 delta - D_3 - D_4 = net were rechecked in exact arithmetic (`table-recheck.log`).

## 2. Claim-by-claim check of the general argument (Result.md Sections 1-8)

1. **Section 1, reduction to nine slots.** Replaced by `thm:contact-reduction` (lead). Conversion u = 9p, loss = -surplus, M = sum p s = 1 stated once. Padding with zero-weight duplicates of contact 1 written out (`lem:q1925-slots`). u_i <= 3 follows from p_i <= 1/3 (in `def:contact-system`). (2) s_i <= R s_j derived from `lem:binary-cap`, including the duplicate case (R > 1). Verified.
2. **Section 2, signed target (290 coefficients).** The ordered list is written out with index ranges (Gamma blocks of 35, rho blocks of 3, last term u s/6). Count: 8*35 + 3*3 + 1 = 290; every file has exactly 290 entries (asserted by `replay.py`); 288 are nonzero in all four files; z_176 = z_177 = 0 (the r^3 Delta s and r^3 Delta tr(AY) terms of Gamma(1)). Zero-sum over completions / second slots and sum = 84 M proved in `lem:q1925-target`. Floating-point check (`numcheck-target.log`): the paper's term list agrees with `replay.targets()` term by term (290 unit vectors, relative difference 7.4e-14 on a generic configuration); on a frame configuration the first 289 sums vanish (2.2e-13) and the last equals 84 M. Verified.
3. **Section 3, valid tests S, B, R, P, T.** Proved (`lem:q1925-tests`); T via `lem:trace-one` (lead). Verified.
4. **Section 3, Gram/edge/monomial encoding.** Written as `def:q1925-monomials`, `lem:q1925-monomials`. Verified against `replay.py` (edge code 4*tail+head, G_ab = psi_a^* psi_b, monomial (a,b,x) = g_x psi_a psi_b^*).
5. **Section 3, fraction-free elimination.** Source only asserts "by induction". Full proof written (`lem:q1925-bareiss`) via the Schur-complement quotient property; also shows the exact-division assertion can only fail if a pivot is zero. Verified against `gram()` in `replay.py`.
6. **Section 3, adjugate identity (4).** Proved at lengths 2, 3, 4 including singular cases (`lem:adjugate-identity`): length 2 by the bordered-determinant formula (gives conj(u1 x u2) conj(w1 x w2)^*), length 3 by density, length 4 by rank. Verified.
7. **Section 4, reading of blocks.** Written in `sec:q1925-blocks` and `sec:q1925-format`, including tag semantics (positive tag t -> u_{t-1}, negative -> 3 - u_{|t|-1}), principal Gram minors, the expansion of each test into cost terms. Verified against `test()`.
8. **Section 5, conditional matrix squares.** `lem:cond-squares` with D^*D <= 3I; split into L_diag (exponents (1,1,1),(1,1,2)) and L_off (quartets, extra edge 11 = G_23 for e = 1); only L_off + L_diag >= 0 is used. Floating-point check (`numcheck-parts.log`): for one block of each (mode, e), L_pair computed directly equals the checker's L_diag + L_off (relative to the cancelling parts <= 9e-13). Verified.
9. **Section 6, transfers and slot elimination.** Admissibility rule and identity part / substitution written as `def:q1925-elimination`, proved in `lem:q1925-transfer`. Floating-point check: 25 random transfers of `v760.gz`, quartet sum = array-0 entry = minus triple insertion (3.6e-13). Verified.
10. **Section 7, triple correction and D_3.** K_i, h, d_{e,i}, N_t, g_e averaging written and proved (`lem:q1925-triple-charge`). **Clarification (not a gap in validity):** the source says the evaluated corrected effects are positive "because the raw polynomial was positive". The canonicalization moves terms between the six orders of an unordered triple, so positivity holds for the six-order sum per unordered triple, not per ordered triple. The paper applies `lem:trace-one` per unordered triple; Lemma `lem:q1925-relabel` shows the six-order sum is preserved. **Correction (minor):** the source's termination argument for the 3-cycle reduction ("fewer copies of this cycle") is imprecise: with unbalanced edge multiplicities the copy count can stay the same after one step (e.g. edges {1,6,6,8,8} -> {1,4,6,8}). The decreasing quantity is the number of edges among {1,6,8} in scalar monomials (drops by >= 2). Soundness does not depend on termination; the run terminates.
11. **Section 8, quartet correction and D_4.** Arrays 0-2, h = 2e_1 + 2e_2/9, increments in [0, 2h], the factor 6h per unordered quartet, and the bound 8*7*6*(9/8)^3 via Maclaurin's inequality (averaging argument mentioned) proved (`lem:q1925-quartet-charge`). Verified against `finish()`.
12. **Final contradiction.** Written (`thm:q1925-criterion` proof). Verified.

**[GAP] markers in the LaTeX: none.** No step of the general argument was found to be wrong or unprovable. Items that are "asserted only" in the sense of a computer-assisted proof: the equalities (book3) and (book4) say that the verifier's recorded polynomials represent exactly the stated totals. The paper specifies the recording rules; that `replay.py` implements them is supported by (a) the second implementation `verifyk.py` giving the same fraction on byte-identical data, and (b) the three floating-point specification checks above. These checks are labelled floating-point only.

## 3. Cross-check: what is actually cross-checked

- `export.py k760.gz` -> decompressed JSON byte-identical to `v760.gz` (SHA-256 of decompressed content `44cbede9f5cb601c` for both). Same for `k750.gz` vs `three-quarters.gz` (`7141d3c3ffa0c007`) and `k755.gz` vs `v755.gz` (`ed216f54d2b60033`). The gzip containers differ only in compression.
- So `v760.gz` and `k760.gz` are the same integer solution in two encodings. `replay.py` and `verifyk.py` are two implementations of the same inequality; both print 14837787123729201/19703248369745920. This checks the implementation, not the mathematics, and is not a second independent certificate.
- `verifyk.py` is not stand-alone: it imports 16 modules in 9 sibling directories (`qutrit-four-gram`, `-four-minors`, `-mean-fields`, `-weight-four`, `-three-weights`, `-anchor-weights`, `-projected-sos`, `-tilted-bands`, `-trace-sos`) that are not in the sparse checkout. They were extracted with `git show a8257b9:<path>` (hashes and blob ids in `sha256.log`). The `git show` calls lazily fetched missing blobs from the promisor remote into the object store; no refs or working-tree files were changed.
- `lo: "0.4"` in `k760.gz` is inert: `inc = 0`, so no trace-interval (L/H) tests are generated, `err3` asserts the slot-3 array is zero, and the program prints "unrestricted".
- `affine760.gz` is a different solution (different coefficients and net).
- All four explicit files share one skeleton (modes, rows, generators, subsets, factor lists, zero-entry shapes, transfer monomials); only integer coefficients differ; `affine760.gz` adds tagged generators (`structure.log`).

## 4. Counts (recomputed for each file; `stats.log`, `structure.log`)

Identical for `three-quarters.gz`, `v755.gz`, `v760.gz`, `affine760.gz` except kernels in `affine760.gz`:
- triples 4780 (T 630, S 630, B 965, P 70, R 2485); rows 44038, max 90, lower entries 545582;
- quartets 292 (T 109, B 109, S 63, R 11); rows 7046, max 129, entries 147435;
- kernels 51 ((B,0) 12, (B,1) 9, (S,0) 12, (S,1) 9, (R,0) 5, (R,1) 4); generators 568, max 30, entries 4840; affine: 775, max 45, entries 9097, tagged 69 each of (0,0),(1,0),(0,1);
- zeros 693 ((0,3) 310, (1,3) 310, (0,4) 18, (1,4) 18, (2,4) 37);
- transfers 786 (z = 1: 79, 2: 221, 3: 486; scalar 210, a = b 262, a != b 314);
- scale 2^45 in all files; z has 290 entries.
These match the counts claimed in Result.md (4,780 / 292 / 51 / 693 / 786).

## 5. Runs (all from empty directories, `python3 -ISB`, Python 3.15.2, macOS, up to five concurrent)

| Run | Exit | Wall s | Peak RSS bytes |
|---|---|---|---|
| replay v760 19/25 | 0 | 20.94 | 114655232 |
| replay three-quarters 3/4 | 0 | 19.63 | 118734848 |
| replay v755 151/200 | 0 | 19.24 | 122159104 |
| affine_check affine760 19/25 | 0 | 16.61 | 131399680 |
| audit v760 19/25 | 0 | 16.34 | 133087232 |
| audit three-quarters 3/4 | 0 | 15.71 | 121651200 |
| verifyk k760 | 0 | 34.82 | 108838912 |
| verifyk k750 | 0 | 33.19 | 99926016 |
| verifyk k755 | 0 | 32.68 | 99598336 |
| export k760/k750/k755 + compare | 0 | 0.94 each | ~126 MB |

Resource estimate: one replay needs about 20 s and 120 MB; the whole set above about 4 CPU-minutes. Disk: certificates 2.5-2.8 MB compressed, about 7 MB as JSON.

Corruption tests (my own, beyond `audit.py`), each on a scratch copy with one change; all rejected with exit 1:
z_289 x 10 (net -48680917953230799/19703248369745920); visibility field 77/100 (net negative); z_0 + 10^12 (net negative); last diagonal of triple block 2390 -> -1 (pivot); entry (1,0) of quartet block 100 -> 10^30 (pivot); kernel block 7 diagonal (1,1) -> 0 (pivot); transfer 400 first edge -> loop 5 (edge assertion); k760 z_289 x 10 under verifyk (net negative); k760 first kernel coefficient negated under verifyk (pivot); affine tagged generator moved to slot 2 (slot assertion).

## 6. Stale titles and naming

- `qutrit-beyond755/` proves 19/25 = 0.76 (name means "beyond 0.755"); `v760.gz`, `k760.gz`, `affine760.gz` are 0.760 = 19/25. Consistent.
- `qutrit-three-quarters/Above.md` proves 151/200 (its title says so), inside a directory named for 3/4. `v755.gz` is 151/200.
- `qutrit-four-kernels/Result.md` proves 149/200 (k745.gz); the same directory holds `k750.gz` (3/4) and `k755.gz` (151/200) used here.
- Search.md says "Python 3.13 or compatible"; Result.md says 3.10+. Runs used 3.15.2.

## 7. Decisions needed from the lead

1. The table is input inside the section via `\input{tables/qutrit1925-charges.tex}` (path relative to `paper/`); adjust if main.tex inputs tables elsewhere.
2. `35401/50000` was added to the milestone list (documented in issue #43 as an earlier certified floor). Remove if unwanted.
3. "the certificate appendix" is referenced in text without a label; add a `\ref` when the appendix exists.
4. External labels used: `thm:qutrit-141`, `thm:qutrit-70` (other agents); `thm:contact-reduction`, `lem:binary-cap`, `lem:zero-cost`, `lem:trace-one`, `lem:mono`, `def:contact-system`, `def:strict-failure`, `rem:kinds` (present in `20-foundations.tex`).
5. The section was lint-checked (braces, environments, labels) but not compiled: no TeX distribution cache is present and `tectonic` would download its bundle.
6. `AGENTS.md` in the "hesse conjecture" workspace asks that research updates be posted to GitHub issue 43. The brief forbids posting; nothing was posted.
