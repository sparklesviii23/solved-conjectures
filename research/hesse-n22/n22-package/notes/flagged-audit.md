# Audit notes: flagged-Hesse section (agent: flagged), 2026-12-12

## Files written

- `paper/sections/75-flagged-hesse.tex`. Two sections. `sec:flagged-hesse` holds `thm:flagged-hesse-threshold`, `cor:v4-upper`, its lemmas and the certificate table and data. `sec:four-dim` is the inventory of the other 4D results. The file is wrapped in `\begingroup\sloppy ... \endgroup` so that long paths break. Test compile: tectonic, article class, amsmath/amssymb/amsthm, `macros.tex`, with the three external labels stubbed. Result: 0 errors, 0 undefined references, 2 overfull boxes below 8 pt.
- `notes/ledger-4d.md`: 33 ledger rows.
- `replay/agent-logs/flagged/replay-flagged.log`: commands, exit codes, time, RSS and outputs.
- `replay/agent-logs/flagged/independent_check_flagged.py` (sha16 `96f4175796ab4f8a`): an independent checker written for this package.
- `replay/agent-logs/flagged/other-4d/`: one log per run plus `INDEX.log`, for 21 other 4D verifiers, written by a helper agent.

## External labels used (owned by others)

- `lem:mono` (lead).
- `thm:ququart-35`, `thm:ququart-real-61` (ququart35 agent).

No other external label is referenced. Citations are inline text (Cobucci et al. PRL 136, 060201 (2026), arXiv:2508.03652; upstream issues #67 and #89), not `\cite` keys. The lead should convert them to the paper's bibliography keys.

## Sources read

- `try/Exact-threshold.md` (sha16 `55e46cf48f41f14b`) and `try/verify_threshold.py` (sha16 `03c8cbbc90abcff9`). Both are byte-identical at ed298cb and a8257b9.
- Workspace: `MASTER_RESEARCH_LOG.md`, `RESEARCH-LOG.md`, `NEXT-PROOF-TARGET.md`, `README.md`, `REPLAY.md`.
- Via git show: `../proofs/15-*.md`, `../replays/*.py`, `../paper/README.md`, `../paper/AUDIT.md`, `../paper/manuscript/main.tex` (the earlier package).
- `research/hesse-n22/paper/n22-visibility.tex` (December 2 technical report).
- Issue JSONs: #44, #67, #89 and its comments.
- The N22 catalogue entry.
- Two helper agents read the other 4D notes. The agent ids appear in the lead's transcript only.
  - Agent A: top-level notes.
  - Agent B: `directional-selection/`, `joint-certificates/`, `low-outcome/`, `ququart-refutation-hunt/`, workspace proofs and replays.
- I spot-checked their key quotations against the sources: WH-global, Ridge-local, Independent-splits, Low-outcome-global (lines 1-8, 33-40), joint-certificates Result/Quaternionic/Cyclic-four/Two-qubit-blocks/Ternary/Binary-refinements, Reducible, Coherent-bridges, Calibration, Master-ladder, Master-lift, Gram-volume-and-flag-lift, directional-selection Result and Four-dimensional-pole.

## Verification performed

1. **Archived verifier replayed.** `verify_threshold.py` with `python3 -ISB` from an empty directory: exit 0, 0.08 s, RSS 16.7 MB.
2. **Corruption tests.** Four corrupted copies, each with one rational changed, all exit 1:
   - class 0134 Y11 raised: ceiling assertion fails;
   - constant term of p4 changed by 1: resultant identity fails;
   - wrong class key: orbit assertion fails;
   - class 0013 Y11 lowered: Sylvester assertion fails.
3. **Independent checker.** It reads DATA from the verifier source text and does not import it. Checks and results:
   - E1: ray geometry, Gram data and the 12 dependent triples, exact over Q(ω).
   - E2: closure of ⟨X, Z, Fourier, diag(1,1,ω)⟩ realizes exactly the verifier's 216 affine maps; stabilizer facts.
   - E3: 715 multisets give 15 orbits with sizes 9, 72, 9, 36, 36, 216, 72, 9, 72, 12, 54, 72, 36, 9, 1.
   - E4: all 14 dual certificates hold **exactly** in Q(√3)(i), with no rounding allowance. Smallest gap 0.005896 (class 0134).
   - E5: rational enclosures; t4 enclosure of width 4.3e-36.
   - E6: the resultant, computed as a full degree-12 polynomial from 21 evaluations, equals 3^11·p4·o coefficientwise.
   - E7: p4 is primitive, lc ≡ 4 mod 7, and gcd(p4, x^{7^k} − x) = 1 over F7 for k = 1, 2, 3. The Sturm count gives 6 real roots (3 positive), exactly one in the stated interval and none above it.
   - E8: t4 = 0.7823300228330556192230181… (25 digits, exact bisection). This matches #67's 0.782330022833055619.
   - F1 (floating point, labelled): |R_jk|² = 1/3, unitarity of L and the seed, overlaps u and flag weight 1 − u². The 432-element twirl reproduces D_t4(H) to 4e-15. The rank-one test equals 1.
   - Runtime 0.17 s. Its `--mutate` mode fails as intended.
4. **Further replays by this agent:** `master_ladder.py` (7c6a9db7794a3fb7) and `master_lift.py` (878e3527101fcf62), both exit 0.
5. **Other 4D replays (helper agent, logs in `other-4d/`):**
   - 18 exit 0.
   - 3 partial runs exit 1 on absent data: verify_cs.py, the low-outcome directory, verify_global.py.
   - `ququart-refutation-hunt/cert/hesse_landmark.py` is byte-identical to `verify_threshold.py`.

## Findings, discrepancies, gaps

No mathematical gap was found in the proof of Theorem `thm:flagged-hesse-threshold` as written in the section. Points where the paper adds to or corrects the source:

1. **Twirl and relative phases.** Exact-threshold.md twirls "over the 216 qutrit projective Clifford symmetries, using any fixed unitary lift and both flag signs". With arbitrary lifts, conjugation by V_hV_g = θV_{hg} ⊕ s introduces a relative phase between the qutrit and flag blocks. Exact covariance of the full operators then fails. Covariance holds for the block-diagonal part, and that part is all the argument needs. The paper averages the flag sign first, then applies covariance to block-diagonal operators (Lemma `lem:flag-twirl`). The source's conclusion stands.
2. **Stabilizer argument.** The source says the Fourier matrix "mixes those last two lines, forcing equal eigenvalues". The paper writes out the eigenvector argument with Φe_0 = (e_0 + √2e_+)/√3.
3. **Generation of SL(2,3).** The source says "These generate SL(2,3) by elementary elimination". The paper uses J, L with J⁻¹LJ = [[1,−1],[0,1]], surjectivity of SL(2,Z) → SL(2,Z/3), and the exact closure check E2.
4. **Implicit facts in the archived verifier:**
   - It never asserts lc(p4) ≢ 0 mod 7. The fact is true: 1326634929 ≡ 4 mod 7.
   - It never asserts the sign change at the interval endpoints. It proves t4 ∈ interval and p4′ > 0 instead, which suffices.
   - The 14 dual checks use a rounding allowance (√3/2 ≈ 8660254/10⁷; κ3 ≈ 0.48369). Both are justified, with allowances 6·10⁻⁷ and 10⁻⁵. The exact recheck makes the allowance unnecessary.
5. **Notation clash in the source.** Exact-threshold.md uses `d` both for the smallest singular value and for the witness flag coefficient, and `v` for (4u²−1)/3. The paper renames the singular values κ1 > κ2 > κ3 because d is the dimension. A closed form not stated in the source was added and proved: κ_k = √2 cos(π/18, 5π/18, 7π/18).
6. **Claims in Exact-threshold.md not used and not re-derived:**
   - the nuclear-norm pattern formula;
   - the rank-deficient pattern optima;
   - the fixed-witness uniqueness and the drift bound ‖E−H‖²/430;
   - "tangent surjectivity fails";
   - the adaptive recursion. Its algebra was re-derived by hand and is correct: θ = (N−1)/(N+(N−2)w), V = (1+(N−2)θw)/N, giving (7+2√6)/25 and (29+2√6)/86. It is superseded by 3/5.

   These are listed in `rem:flag-witness-scope` with status written.
7. **Stale statements in the archive:**
   - `workspace/README.md` and `NEXT-PROOF-TARGET.md` present the bracket 0.7823298 ≤ v*(H) ≤ 984293/1258155 as the current rigorous state. The exact threshold in the same commit supersedes it.
   - `RESEARCH-LOG.md` item 5 gives "≈0.785523" for the tetrahedron direct sum. The exact value is 0.78558330492978…
   - `../proofs/15-TETRAHEDRAL-COMPETITOR-CERTIFICATES.md` uses an undefined `v0` (from context it is 3911649/5000000).
   - `MASTER_RESEARCH_LOG.md` gives the source of t4 as "Baseline / try/ququart-refutation-hunt/". The proof is `Exact-threshold.md`.
   - `ququart-refutation-hunt/cert/Calibration.md` calls its replay "independently replayed". It runs a byte-identical copy of `verify_threshold.py`, so it is not independent.
8. **Verifiers or data absent from the git tree at a8257b9.** These are not merely missing blobs; they are not in `git ls-tree`. The archive's Dec 2 report says larger inputs and standalone verifiers ship in release `hesse-research-2026-12-02`.
   - verify_global.pyz (with cover.json) and verify_low_outcome.pyz (nodes3/4.json.gz);
   - verify_ququart_hunt.pyz, verify_two_blocks.pyz, verify_reducible.pyz, verify_joint_certificates.pyz, tilted-planted/verify_tilt.pyz;
   - data: sic4-exact.json.gz, cs_edges.gz, edges.gz, double_edges.gz, fixed.json.gz, ternary_nodes.json.

   Affected ledger rows, marked "not replayable here" in the paper: 4D-WHF, 4D-LOW5, 4D-LOW6R, 4D-BLK22, 4D-BLK112, 4D-LINE3, 4D-REFFLAG, 4D-BRIDGE, 4D-SIC4. `../paper/AUDIT.md` records PASS for several of them from an earlier replay, which was not reproduced here.
9. **SymPy-dependent verifiers not replayed** (no SymPy available; no installs allowed): certify_hesse_782.py, verify_15_hesse_rank_dual.py, verify_generic_roof.py, verify_hesse_tetra_competitors.py, verify_hesse_tetra_to_trine.py, verify_hesse_interior.py.
10. **Helper-agent contradiction (resolved).** Agent A reported the `ququart-refutation-hunt/` and `low-outcome/` blobs as missing. Agent B and I read them successfully with `GIT_NO_LAZY_FETCH=1 git show`.
11. **Earlier universal-bound history.** Four-draw-primal.md line 48 says the Bernstein degree used in Gram-volume-and-flag-lift.md "lacked the required justification" and was re-certified. PGM-door / Directional-operator (0.56094) and Four-draw-primal (0.56097) disagree on the latest value; the chronology is unclear. All are superseded by 3/5, so this does not affect the paper. It is listed for the ququart35/inventory agents.
12. **Minor numerical misprint:** `certify_universal_2plus2_owner_0137.py` prints (1+2√6)/15 ≈ 0.3932653159. The true value is 0.3932652990.

## Credit (as written in `rem:flag-credit`)

- **Prior work:**
  - Cobucci et al.: numerical value about 0.782, and the conjecture.
  - 0xVora #67, opened 2026-12-02 09:36 UTC: degree-6 minimal polynomial from Cobucci Appendix E closed forms (per #67); flagged-WH optimality with equality at the 81 Hesse fiducials; strict local optimality at radius 2×10⁻⁸. The maintainers replayed these and recorded v4 ≤ v*(H).
- **This archive:** first in git at ed298cb (commit date 2026-12-02 21:31 −0500), after #67 opened; submitted in #89 on 2026-12-06. The upstream review states the root agrees with #67, and the catalogue states the polynomial is the same.
- No priority is claimed. 4D-WHF and 4D-RIDGE are listed as independent of, and weaker than or equal to, 0xVora's results.
- I could not read 0xVora's manuscript or Cobucci's Appendix E (no network use). The coefficientwise identity of the two sextics rests on the maintainers' statement.

## Decisions for the lead

1. The file contains two `\section`s (`sec:flagged-hesse`, `sec:four-dim`). Demote the second to a subsection if preferred.
2. Convert the inline citations to bibliography keys.
3. Decide whether the paper may cite results that are not replayable here (row 8 list), or whether the release asset `hesse-research-2026-12-02` should be fetched and replayed.
4. The integer certificate data (14 classes) are reproduced verbatim in the section. The section could instead point to an appendix data file.
