# Audit: #89 ququart bound v_4 >= 3/5 and its 7/10 qutrit dependency (agent ququart35)

Scope: `paper/sections/40-ququart-35.tex`, `paper/sections/41-qutrit-70.tex`,
`paper/tables/ququart35-profiles.tex`, `paper/tables/qutrit70-bands.tex`,
`tools/ququart_tables.py`, `tools/ququart_examples.py`, `tools/ququart_corruption.py`,
logs in `replay/agent-logs/ququart35/`.
Paths below are relative to TRY = `research/hesse-n22/workspace/try` at `a8257b9`.
`git diff --stat ed298cb a8257b9 -- free-mass-cover joint-certificates/qutrit-moments` is empty,
so every cited file is identical at the original #89 commit. Working-tree blobs of the three
ququart archives equal the `a8257b9` blobs (`git hash-object` = `git rev-parse`).

## 1. Claim-by-claim status

| # | Claim (label) | Source | Kind | Checked how | Result |
|---|---|---|---|---|---|
| 1 | v_4 >= 3/5 (`thm:ququart-35`) | `free-mass-cover/ququart/transfer/Transfer.md`, `verify_transfer.pyz` (7b6fd81a2abd793f) | computer-assisted (exact) | replay exit 0, output = `replay.txt`; proof written line by line | holds, modulo shared lemmas of other agents (Section 4) |
| 2 | v_3 >= 7/10 (`thm:qutrit-70`) | nested `qutrit.pyz` = `fixedframe/paircover/verify_pair_cover.pyz` (cfdf28bab850d09a), its `Pair-cover.md`, `Polar-pairs.md` | computer-assisted (exact) | standalone replay exit 0 (14.3 s); also run inside claim 1 | holds; also implied by `thm:qutrit-141` + `lem:mono` (141/200 > 7/10) |
| 3 | Transfer / pivot (`lem:transfer`, `cor:pivot`) | Transfer.md "Pivoting" | written proof | algebra rederived; coefficients 1/10 = 1/10 shown; identity sum p_i G_i = K(1-rho) - v proved for all v | holds |
| 4 | m <= 43/100 at 3/5 (`lem:q4-small`), surplus 173013/664665800 | Transfer.md "Small minimum", `transfer.py:small_tail` | written + exact arithmetic | all fractions recomputed by `tools/ququart_examples.py` [1] | holds; bound positive for m < 71595751/166166450 ~ 0.43087 |
| 5 | m <= 27/80 at 7/10 (`lem:q3-small`), surplus 7181/1539727000 | `Polar-pairs.md`, `verify.py:small_tail` | written + exact arithmetic | recomputed; positive for m < 0.33752 | holds |
| 6 | 16 profiles cover [43/100,1] (`prop:q4-profiles`) | `profiles/3-5_*.json` in archive | computer-assisted (exact) | replay; cells and pair-polynomial counts recomputed from JSON by `tools/ququart_tables.py` without the verifier | 661 cells (= sum of per-profile counts from JSON), 241715 pair polynomials; both equal the verifier log per profile |
| 7 | 9 bands cover [337/1000,1] at 7/10 (`prop:q3-bands`) | nested `profiles/7_10-min-*.json` | computer-assisted (exact) | as above | 486 cells, 249048 cubics; equal the log |
| 8 | STAR4 positivity, raw visibility w0 = 1116095993893/2e12, h_*, kappa | `Centered-stars.md` "Dimension four", `star_base.py` QUQUART | computer-assisted (exact) + written means | replay (30/33/63/3 boxes); w0, h_*, g recomputed; E[DQ|X]=(I-X)/8 proved and checked exactly | holds (degree bounds: see Section 3, item U1) |
| 9 | Repeated-draw polynomials U,V,Y,X (d=4) | `transfer.py:poly4` | exact | obtained symbolically by evaluating `minors` on a polynomial argument; equal to the verifier's interpolation | holds; numerators are cubics (x^4 terms cancel) |
| 10 | d=3 repeated-draw formulas h,b_X,b_Y,b_Z of `pairs.py` | `pairs.py:polynomials` | exact | symbolic comparison with `star_base.minors` at t=1, s=0 (examples [2c]) | identities hold |
| 11 | Jointly real ququart inputs at 61/100 (`thm:ququart-real-61`) | `Universal-spare.md` last section, `verify_spare.pyz` (994c8dcd133d31d8) | written reduction + computer-assisted N=10 row | replay exit 0 (N=10: 1139 collision intervals, 240 cubics) | holds; restricted |
| 12 | <=3,5,8,11 outcomes at 131/200, 5/8, 61/100, 3/5 (`prop:q4-outcome-count`) | `Universal-spare.md` table | written + computer-assisted | replay; extremal-maximizer argument written out | holds; restricted; k=11 superseded |
| 13 | v_4 >= 59/100 (N=16 row) | `Universal-spare.md` | computer-assisted | replay (1344 intervals, 240 cubics) | holds; superseded by claim 1 |
| 14 | v_4 >= 5669/10000 (STAR only) | `Centered-stars.md` | computer-assisted | replayed in three archives | holds; superseded |
| 15 | common reducing line >= 0.66361698 | `Universal-spare.md`, uses `Master-lift.md` | arithmetic only checked | `verify_spare.pyz` checks only (4w-h)/(4-h) with a sqrt(3) bound | **GAP** (lift formula not proved here; not used); marked in `rem:q4-reducing-line` |
| 16 | 7/10 small tail up to 37/100 via both binary orientations | `Polar-pairs.md` second section | claimed, "recovery verifier" | not part of the nested certificate (which checks only 27/80) | not used; not verified here |
| 17 | Whitened flagged-Hesse ququart at 0.79145, radius 53/1000 | `Ququart.md`, `verify_ququart.pyz` | out of scope | not replayed by this agent | belongs to the flagged-Hesse inventory |

## 2. Stale titles and discrepancies

- `Ququart.md` is titled "Removing one ray from flagged Hesse". Its content is the 0.79145
  whitened-frame simulation and a 53/1000 perturbation radius near t_4. It contains no 59/100 or
  0.5669 material. The brief describes it as "earlier 59/100 / 0.5669 material"; that material is
  in `Universal-spare.md` (59/100, the N-family, real inputs) and `Centered-stars.md` (5669/10000).
- `Universal-spare.md` is titled "Every finite ququart POVM is simulable at visibility 0.59". The
  title matches its body (N=16 row), but its first paragraph already announces the later 3/5 result
  of `Transfer.md`. Correct statement of the file: unrestricted 59/100; restricted rows
  N=6/8/10/12 at 131/200, 5/8, 61/100, 3/5; jointly real inputs at 61/100.
- `Universal-spare.md` says "1,344 dyadic intervals"; that is the N=16 count. The counts are
  830, 957, 1139, 1224, 1344 for N = 6, 8, 10, 12, 16.
- `Universal-spare.md` lists `0 <= mu <= 1` and `beta, eta >= 0`; the data contain beta slightly
  above 1 (e.g. N=12, interval 4: 1000000660/1e9) and 1-beta-eta < 0. This is legitimate because
  Gamma = sum p_i xi_i is an identity (the note says so); the paper states it. The mixing weight
  (`mix`, called chi in the paper) equals 1 in every interval for every N, so the old recovery C_0
  is never used; T_0 is negative in some intervals (allowed).
- `Transfer.md` describes an optional omega inequality. All 16 archived profiles have omega = 0 or no
  omega key, so that inequality is inactive and is not proved in the paper. The only file using
  omega = 1 is the loose `profiles/3-5_19-20_1-1.json`, which `build.py` deliberately excludes; the
  extracted verifier accepts it (16 cells, 4602 pair polynomials), but `[47/50,1]` makes it redundant.
- The loose profile directory has eight files not in the archive: `3-5_19-20_1-1.json` and seven
  `593-1000_*.json` (v = 593/1000). They are not part of the certificate. One of them
  (`593-1000_19-20_1-1.json`) also passes the extracted verifier.
- All 16 archive profiles and all 9 nested bands are byte-identical to the loose copies
  (`free-mass-cover/ququart/transfer/profiles/`, `free-mass-cover/fixedframe/paircover/profiles/`).
- `transfer.py:verify` asserts `0 < v <= 3/5`, not `v = 3/5`. Every archived profile has v = 3/5.
  The paper proves the profile lemma at v = 3/5 only. (The gamma term is valid for all v because
  sum_i p_i G_i = K(1-rho) - v holds exactly; the lambda terms use G_i >= G'_i, valid for v <= 3/5.)
- Nested band decoder: for files with a `scale` key the last coefficient `coefs[-1]` is not read;
  in all nine bands it equals 8*pad (a leftover of the float format, where pad = min(1/5000, coef/8)).
- `/usr/bin/time -l` on the outer archive reports only the parent process; the nested `qutrit.pyz`
  child was measured separately (25.3 MB).
- Variable naming: `pairs.py` and `star_base.py` call the fifth STAR coefficient `k` or `f`;
  `Universal-spare.md` uses `x_i` for the conditional spare gain, which clashes with overlaps x_ij.
  The paper uses f, xi_i, and chi for the mixing weight, and m_0, j_0, u_0, T_0, K_0 for the STAR
  constants to avoid clashes with m (normalized minimum) and K = 4/5.
- `Polar-pairs.md` (second section) claims coverage of m <= 37/100 at 7/10 by a "recovery
  verifier"; the shipped 7/10 certificate uses only 27/80. Not used.
- Relation to the 141/200 checker (written in `sec:q3-vs-141`): `pairs.py` (141 archive),
  `verify.py` (qutrit.pyz) and `pair_tools.py` (verify_transfer.pyz) are byte-identical;
  `star_base.py` identical in all three and to `check.py`. `previous.py` (141 archive) differs from
  `pairs.py` only in: no import fallback, `polar_majorant` (B=33/250, v-dependent C) replaces the
  q=3/4 tangent in the row term, no `small_tail`.

## 3. Unproved or externally supported steps

- U1 (minor). Separate-degree bounds (4n,3n,3n,n) of the STAR chart minors and (4,3,3,1) of the
  spare scalar in ambient dimension 4. The paper gives the structural argument for the spare scalar
  (degrees (3,2,2,1)) and cites `lem:star` for the minors; `tools/ququart_examples.py` confirms the
  degrees at a generic rational point ((4,3,2,1), (8,5,5,2), (11,7,7,3), (3,2,2,1)), and the verifier
  cross-checks each interpolated tensor at one off-grid point. A full symbolic degree proof for the
  minors is expected in `lem:star`.
- U2 (GAP, unused). `rem:q4-reducing-line`: the 0.66361698 common-reducing-line bound.
- U3 (dependency). The d=3 repeated-draw formula (F_i = dI + b_X P_i + b_Y P_j + b_Z(P_iP_j+P_jP_i)
  with the polynomials of `pairs.py`) is attributed to `lem:star`. It is cross-checked symbolically
  against `minors` but its derivation from the STAR definition is the qutrit-141 agent's.
- No step of the ququart profile argument, the transfer lemma, the d=4 small tail, the spare-line
  savings or the profile lemma was found false. Every coefficient of `row_check` and `pair_check`
  is derived in `lem:q4-profile` (including 2/15, 16/15, 4/3, 1/12, 1/3, 4/9, tau = 1/16, 10^-11).

## 4. Labels used from other agents (must exist with this content)

- Lead: `thm:contact-reduction` (n <= d^2, linearly independent rays, Steps 1-7 used in
  `thm:ququart-real-61` and `prop:q4-outcome-count`), `cor:sufficient`, `lem:binary-cap`,
  `lem:trace-one`, `lem:sampling`, `lem:zero-cost`, `lem:mono`, `def:contact-system`.
- qutrit-141 agent: `lem:star` (chart, positivity, means, h_*, repeated-draw singleton formula,
  conditional-mean-zero of H, J, K terms), `lem:polar-pair` (d=3 sampler, polar population
  theta(x)), `lem:normal-mean`, `lem:pair-caps` (trace-norm cap; the paper repeats its short proof
  for d=4), `lem:bernstein` (tensor Bernstein test; `root_check` cubic test with bisection),
  `thm:qutrit-141`.

## 5. Replays and corruption tests

See `replay/agent-logs/ququart35/commands.txt`. All runs `python3 -ISB` from empty directories,
assertions on. Corruptions T1-T7 (one profile rational; one nested band rational; delete a profile,
gap (61/100,17/25); delete a nested band; `-O`; one rational in `spare_tangents.json` policy; one
row multiplier x100) all exit nonzero. Control C1 (row multiplier T_1 set to 0) is accepted, which
is correct: T_1 multiplies sum_i (p_i s_i - 1/N) = 0.

## 6. Decisions for the lead

1. Section order: 40 cites `thm:qutrit-70` from 41 (forward reference). Swap if preferred.
2. The tables are `\input{tables/...}` from inside the sections (paths relative to `paper/`).
3. `thm:qutrit-70` is kept as an independent proof; a remark notes that `thm:qutrit-141` implies it.
4. GitHub posting required by the workspace AGENTS.md was not done (the brief forbids it).
5. Test compilation with tectonic (minimal preamble) succeeds; remaining overfull boxes are < 45 pt;
   all unresolved references are labels owned by other agents.
