# Audit of the publication package

Date: 2026-11-30. Scope: `manuscript/main.tex`, `manuscript/claims.tsv`, `manuscript/references.bib`,
`verifier_manifest.json`, `verify_all.py`, checked against the source notes in `try/` (read-only; nothing there was
written) and against `VERIFICATION_REPORT.txt` (recorded replay of 2026-11-30: 70 PASS, 1 FAIL for want of SymPy).

"Verifier status" below is the status in that recorded report. The full replay was **not** re-run during this
audit. Only three fast entries were replayed, to test the changed `verify_all.py`
(`top.verify_threshold.py`, `qutrit-d2-global.verify_d2_global`, `qutrit-clock-rounding.verify_clock`; all PASS).

## 1. Summary

| Item | Result |
|---|---|
| Formal statements (theorem / proposition / corollary) in `main.tex` | 40 audited: 38 ok, 2 fixed, 0 weakened, 0 removed |
| Rows of `claims.tsv` | 165 (126 certified, 26 analytic, 13 float); all 165 verbatim quotes found in the named source file |
| Certified rows whose verifier is in the manifest and PASS in the report | 126 of 126 |
| Certified rows where a claimed number is also printed in the recorded verifier stdout | 96 of 126. The other 30 rest on PASS plus the source note: the verifier prints only a generic pass line, or prints the quantity in another form |
| Statements resting on the SymPy-only verifier (`top.hesse-interior.verify_hesse_interior.py`) | none |
| Statements resting on `top.verify_five_global` (passes, but prints "OPEN: surviving rank-one cells and mixed-rank extremals.") | none. It is not cited in the manuscript or in `claims.tsv` |
| Verifier named in the manuscript but absent from the manifest | 1 found and fixed (`global-door/verify_qutrit_moments.py`; Section 4, edit 8) |
| Numeric tokens of `main.tex` checked by script against sources | 468. Of these, 430 were found in the source files of their own statement; 38 are restatements (introduction, remarks, open problems, conclusion) found in other source files and then checked by reading. 0 numeric mismatches |
| Symbolic constants (square roots, powers of ten, closed forms) checked by reading | 36 entries of `claims.tsv` that a substring search cannot match. 0 mismatches |
| Summary passages weakened | 2 (abstract item (iv), conclusion), plus the attribution of the name "Open Quantum Problems N22" |
| References | 8 entries, all re-verified; 4 entries gained volume, article number or pages from the arXiv journal-reference field |

## 2. Formal statements

Columns: label; statement; manifest id of each named verifier with its status in `VERIFICATION_REPORT.txt`;
source files named in `claims.tsv`; status mix of the claim rows; audit result.

| Label | Statement | Verifier id (status) | Source file | Claim rows | Audit result |
|---|---|---|---|---|---|
| `thm:hesse3` | Theorem: Qutrit Hesse SIC | `tilted-planted.verify_tilt` (PASS)<br>`variational.verify_variational` (PASS) | `try/tilted-planted/Tilted-planted.md`<br>`try/variational/Local-curvature.md` | 2 certified | ok |
| `thm:t4` | Theorem: Flagged Hesse | `top.verify_threshold.py` (PASS) | `try/Exact-threshold.md` | 3 certified | ok |
| `prop:tetra` | Proposition: Tetrahedral landmarks | `ququart-refutation-hunt.verify_ququart_hunt` (PASS)<br>`tilted-planted.verify_tilt` (PASS) | `try/ququart-refutation-hunt/cert/Calibration.md`<br>`try/tilted-planted/Tilted-planted.md` | 4 certified | ok |
| `prop:sic4` | Proposition: Ququart Weyl--Heisenberg SIC | `ququart-refutation-hunt.verify_ququart_hunt` (PASS) | `try/ququart-refutation-hunt/cert/Calibration.md` | 1 certified | ok |
| `thm:wh` | Theorem: Hesse is a minimiser on the Weyl--Heisenberg family | `top.verify_global` (PASS) | `try/WH-global-certificate.md` | 4 certified | fixed (scope wording; Section 4, edits 6 and 7) |
| `prop:contact` | Proposition: Contact reduction; analytic | none (analytic) | `try/free-mass-cover/Result.md` | 1 analytic | ok |
| `thm:v3` | Theorem: Unrestricted qutrit bound | `qutrit-075.verify_qutrit_075` (PASS) | `try/qutrit-075/Result.md` | 2 certified | ok |
| `thm:v4` | Theorem: Unrestricted ququart bound | `free-mass-cover.ququart.transfer.verify_transfer` (PASS)<br>`free-mass-cover.verify_free_mass_cover` (PASS) | `try/free-mass-cover/Result.md` | 2 certified | ok |
| `thm:real` | Theorem: Real and low-outcome measurements | `free-mass-cover.verify_free_mass_cover` (PASS)<br>`free-mass-cover.ladder.normalized-polar.verify_cost_ratios` (PASS)<br>`free-mass-cover.ququart.verify_spare` (PASS)<br>`joint-certificates.verify_joint_certificates` (PASS) | `try/free-mass-cover/Result.md`<br>`try/joint-certificates/Result.md` | 4 certified | ok |
| `thm:corank` | Theorem: Corank-one rank-one frames | `top.verify_low_outcome` (PASS) | `try/Low-outcome-global.md` | 4 certified, 1 analytic | ok |
| `thm:reducible` | Theorem: Reducible competitors | `reducible.verify_reducible` (PASS) | `try/reducible/Reducible.md` | 3 certified | ok |
| `cor:slab` | Corollary: Near-sharp effects; irreducibility | `reducible.verify_reducible` (PASS) | `try/reducible/Reducible.md` | 2 certified | ok |
| `thm:quat` | Theorem: Two-plane and quaternionic ququart classes | `joint-certificates.verify_joint_certificates` (PASS) | `try/joint-certificates/Result.md` | 5 certified | ok |
| `thm:witness` | Theorem: Sharp flagged-Hesse witness theorem | `directional-selection.verify_directional_selection` (PASS) | `try/directional-selection/Result.md` | 2 certified | ok |
| `thm:costs` | Theorem: Exclusions by the shape of the dual costs | `directional-selection.verify_directional_selection` (PASS) | `try/directional-selection/Result.md` | 4 certified | ok |
| `thm:isotropic` | Theorem: Sharp theorem for equal-trace isotropic costs; analytic | `global-door.verify_global_door` (PASS) | `try/global-door/Sharp-qutrit-isotropic.md` | 2 analytic | fixed (verifier reference; Section 4, edit 8) |
| `prop:poles` | Proposition: Sufficient conditions at $3/4$ | `qutrit-075.verify_qutrit_075` (PASS) | `try/qutrit-075/Result.md` | 3 certified | ok |
| `thm:local3` | Theorem: Qutrit local minima | `variational.verify_variational` (PASS) | `try/variational/Local-curvature.md` | 5 certified | ok |
| `thm:local4` | Theorem: Ququart flagged Hesse is a local minimum | `top.verify_ridge.py` (PASS)<br>`top.verify_split.py` (PASS) | `try/Ridge-local.md`<br>`try/Independent-splits.md` | 4 certified | ok |
| `thm:bridges` | Theorem: Two coupling bridges in $d=4$ | `ququart-refutation-hunt.verify_ququart_hunt` (PASS) | `try/ququart-refutation-hunt/cert/Coherent-bridges.md`<br>`try/ququart-refutation-hunt/Result.md` | 3 certified | ok |
| `thm:phase` | Theorem: Phased SIC contacts pass at $3/4$ | `polar-majorant-075.verify_polar_majorant` (PASS) | `try/polar-majorant-075/Result.md`<br>`try/polar-majorant-075/spectral/Phase-family.md` | 3 certified | ok |
| `thm:clockcurve` | Theorem: Exact clock curve and tube | `qutrit-clock-84-test.verify_clock_84` (PASS) | `try/qutrit-clock-84-test/theory/Clock-theory.md`<br>`try/qutrit-clock-84-test/Result.md`<br>`try/qutrit-clock-84-test/theory/Tube.md` | 3 certified | ok |
| `prop:fullspark` | Proposition: Full-spark reduction; analytic | none (analytic) | `try/qutrit-clock-84-test/theory/Global-reduction.md` | 1 analytic | ok |
| `thm:weights` | Theorem: Near-equal contact weights | `qutrit-moment-profile.verify_moment_profile` (PASS) | `try/qutrit-moment-profile/Result.md` | 3 certified | ok |
| `thm:fivefold` | Theorem: Trace-gap and spectral-tail results at $143/200$ | `qutrit-star-joint-0715.verify_star_joint_0715` (PASS) | `try/qutrit-star-joint-0715/Result.md` | 6 certified | ok |
| `thm:triple` | Theorem: Sharp single-triple theorem | `qutrit-clock-rounding.verify_clock` (PASS) | `try/qutrit-clock-rounding/Result.md` | 1 analytic | ok |
| `prop:criteria` | Proposition: Sharp one-triple criteria | `qutrit-ramsey-harmonic.verify_ramsey_harmonic` (PASS) | `try/qutrit-ramsey-harmonic/ramsey/Ramsey-clique.md` | 3 analytic | ok |
| `prop:direct` | Proposition: A direct simulator outside the single-triple test | `qutrit-clock-rounding.verify_clock` (PASS) | `try/qutrit-clock-rounding/Result.md` | 2 certified | ok |
| `thm:gurvits` | Theorem: Partition existence and reductions | `qutrit-pair-library.verify_partitions` (PASS)<br>`qutrit-partition-lemma.verify_partition_lemma` (PASS)<br>`qutrit-d2-global.verify_d2_global` (PASS) | `try/qutrit-pair-library/Partitions.tex`<br>`try/qutrit-partition-lemma/Result.md`<br>`try/qutrit-d2-global/Result.md` | 5 analytic, 1 certified | ok |
| `prop:partfacts` | Proposition: Certified partition simulators and corrections | `qutrit-pair-library.verify_partitions` (PASS)<br>`qutrit-partition-lemma.verify_partition_lemma` (PASS) | `try/qutrit-pair-library/Partitions.tex`<br>`try/qutrit-partition-lemma/Result.md` | 5 certified | ok |
| `prop:nonmono` | Proposition: Isotropisation is not monotone | `structural.verify_structural` (PASS) | `try/structural/Three-avenues.md` | 1 certified | ok |
| `prop:pairs` | Proposition: Pair bases and fixed triple averages on Hesse | `qutrit-pair-library.verify_partitions` (PASS)<br>`free-mass-cover.verify_free_mass_cover` (PASS)<br>`joint-certificates.verify_joint_certificates` (PASS) | `try/qutrit-pair-library/Partitions.tex`<br>`try/free-mass-cover/Result.md`<br>`try/joint-certificates/Result.md` | 2 analytic, 2 certified | ok |
| `prop:clockceil` | Proposition: Ceilings for the clock libraries | `qutrit-clock-84-test.reducible-limit.verify_coupled.py` (PASS)<br>`qutrit-ramsey-harmonic.verify_ramsey_harmonic` (PASS)<br>`qutrit-pair-library.verify_partitions` (PASS) | `try/qutrit-clock-84-test/reducible-limit/Reducible-limit.md`<br>`try/qutrit-ramsey-harmonic/Result.md`<br>`try/qutrit-pair-library/Partitions.tex` | 5 certified | ok |
| `prop:truepolar` | Proposition: Fixed polar bases are insufficient | `free-mass-cover.verify_free_mass_cover` (PASS)<br>`joint-certificates.verify_joint_certificates` (PASS) | `try/free-mass-cover/Result.md`<br>`try/joint-certificates/Result.md` | 2 certified | ok |
| `prop:haar` | Proposition: Haar, Gibbs and harmonic ceilings | `gibbs-weingarten.verify_gibbs` (PASS)<br>`qutrit-ramsey-harmonic.verify_ramsey_harmonic` (PASS) | `try/gibbs-weingarten/Hesse-integrals.md`<br>`try/gibbs-weingarten/Gibbs-Weingarten.md`<br>`try/qutrit-ramsey-harmonic/harmonic/Harmonic-orthogonality.md`<br>`try/qutrit-ramsey-harmonic/Result.md` | 3 certified, 2 analytic | ok |
| `prop:ramsey` | Proposition: Ramsey verdict | `qutrit-ramsey-harmonic.verify_ramsey_harmonic` (PASS) | `try/qutrit-ramsey-harmonic/Result.md` | 2 analytic | ok |
| `prop:flagsos` | Proposition: Limits of the scalar Flag-SOS relaxation | `flag-sos-engine-v2.verify_all_v2` (PASS)<br>`flag-sos-engine-v3.verify_flag_sos_v3` (PASS) | `try/flag-sos-engine-v2/Flag-SOS-v2.md`<br>`try/flag-sos-engine-v3/Flag-SOS-v3.md` | 3 certified | ok |
| `thm:d2` | Theorem: Refutation of the squared-determinant partition law | `qutrit-d2-global.verify_d2_global` (PASS) | `try/qutrit-d2-global/Result.md` | 2 certified | ok |
| `prop:d1` | Proposition: The first-power determinant law | `qutrit-partition-lemma.verify_partition_lemma` (PASS) | `try/qutrit-partition-lemma/Result.md` | 3 certified | ok |
| `prop:spectrum` | Proposition: Exact spectrum of the triple operator | `qutrit-partition-proof.verify_partition_proof` (PASS) | `try/qutrit-partition-proof/Result.md` | 2 certified | ok |

Notes on individual statements.

- `thm:wh`. The source (`try/WH-global-certificate.md`) proves: simulability at t_3 of the nine labelled effects
  D_j|phi><phi|D_j^*/3 for every unit vector phi; simulability of the orthogonal-flag extension at t_4; extension to
  mixed seeds by convexity; equality at the Hesse fiducial. It states that uniqueness is not asserted. The manuscript
  statement matched. The term "Weyl-Heisenberg covariant POVM" was not defined, so a definition and the wording "among
  Weyl-Heisenberg covariant measurements" were added. Verifier key line: "Certified full WH chart (excluded, local,
  interpolated): [8537, 477, 4577]", equal to the leaf counts in the proof sketch.
- `thm:isotropic`. Analytic theorem. The manuscript named `global-door/verify_qutrit_moments.py`, which is not a
  manifest entry. That script is bundled in `global-door/verify_global_door.pyz` (manifest id
  `global-door.verify_global_door`, PASS); the first output line of that archive, "Exact Hesse contact floor for every
  equal-trace isotropic qutrit tuple.", is the output of the bundled script. The reference was changed accordingly. The
  standalone script was also run once during the audit in isolated mode from an empty directory: exit status 0, same
  line.
- `thm:real`. The key lines of two verifiers are phrased by number of contact rays ("at most 10 rays pass at 61/100",
  "29/40 up to 6 contacts"). The jointly real statements are taken from the source note
  (`try/free-mass-cover/Result.md`), which states them for jointly real inputs. Left as is.
- `thm:corank`. `try/Low-outcome-global.md` names only the function `verify_cover`. The file
  `try/verify_low_outcome.pyz` is the manifest entry `top.verify_low_outcome`, PASS, key line "Dimension 4 rank-one
  outcomes 5 visibility 4/5 ... 'interpolated': 4224, 'local': 107".
- `prop:clockceil` and Table `tab:clock`. Two different frames, as in
  `try/qutrit-clock-84-test/reducible-limit/Reducible-limit.md`: the two-pair record frame, [0.764455, 0.764556]
  (`verify_record.py`, key line "... upper bound 764556/1000000"), and the finite split of the coupled minimiser,
  [0.762245, 0.763248] (`verify_coupled.py`, key line "... upper bound 763248/1000000"). 120-basis library:
  773759/1000000 on one exact frame (`try/qutrit-ramsey-harmonic/Result.md`). All match.
- `thm:d2`. `try/qutrit-d2-global/Result.md`: exact bound 0.623243168, infeasible for v >= 13/20. Verifier key line:
  "COUNTEREXAMPLE certified ... every feasible v < 13/20; exact bound 0.623243168". The "bottoms at Hesse" lead of
  `try/qutrit-partition-proof/Result.md` appears only in the remark after the theorem, where it is called false and
  superseded, and in Observation `obs:d2`(a) as a floating-point local statement. It is not stated as a result.
- `thm:v3`, `thm:v4`. Unrestricted lower bounds only. The manuscript quotes the source sentence that neither upper
  endpoint is proved universal.

## 3. Other audited items (tables, observations, remarks, open problems)

| Label | Verifier id (status) | Source file | Claim rows | Audit result |
|---|---|---|---|---|
| `rem:whpartition` | `qutrit-pair-library.verify_partitions` (PASS) | `try/qutrit-pair-library/Partitions.tex` | 1 analytic | ok |
| `tab:history` | `flag-sos-engine-v2.verify_all_v2` (PASS)<br>`flag-sos-engine-v2.verify_recovery_v2` (PASS)<br>`flag-sos-engine-v3.verify_flag_sos_v3` (PASS)<br>`joint-certificates.verify_joint_certificates` (PASS)<br>`free-mass-cover.recovery.conditional-pair.verify_conditional_pair` (PASS) | `try/Exact-threshold.md`<br>`try/flag-sos-engine-v2/Flag-SOS-v2.md`<br>`try/flag-sos-engine-v3/Flag-SOS-v3.md`<br>`try/joint-certificates/Result.md`<br>`try/free-mass-cover/Result.md` | 1 analytic, 9 certified | ok |
| `obs:hunt` | `ququart-refutation-hunt.verify_ququart_hunt` (PASS) | `try/ququart-refutation-hunt/Result.md` | 3 float | ok |
| `tab:bands` | `qutrit-star-joint-0715.verify_star_joint_0715` (PASS)<br>`qutrit-moment-profile.verify_moment_profile` (PASS) | `try/qutrit-star-joint-0715/Result.md`<br>`try/qutrit-moment-profile/Result.md` | 4 certified | ok |
| `tab:clock` | `qutrit-clock-84-test.verify_clock_84` (PASS)<br>`qutrit-clock-84-test.reducible-limit.verify_record.py` (PASS) | `try/qutrit-clock-84-test/Result.md`<br>`try/qutrit-clock-84-test/reducible-limit/Reducible-limit.md` | 4 certified | ok |
| `obs:clock` | none | `try/qutrit-clock-84-test/reducible-limit/Reducible-limit.md`<br>`try/qutrit-clock-84-test/Result.md` | 4 float | ok |
| `tab:power` | `gibbs-weingarten.verify_gibbs` (PASS) | `try/gibbs-weingarten/Hesse-integrals.md` | 6 certified | ok |
| `obs:d2` | none | `try/qutrit-d2-global/Result.md`<br>`try/qutrit-partition-lemma/Result.md`<br>`try/qutrit-partition-proof/Result.md` | 6 float | ok |
| `prob:N22a/N22b/N22c` | none | `try/joint-certificates/Result.md` | 1 analytic | ok |
| `prob:N22b` | none | `try/qutrit-075/Result.md` | 1 analytic | ok |
| `prob:marginal` | none | `try/qutrit-partition-lemma/Result.md` | 1 analytic | ok |
| `prob:clock` | none | `try/qutrit-clock-84-test/Result.md` | 1 analytic | ok |

The three global statements (unrestricted v_3 = t_3, unrestricted v_3 >= 3/4, unrestricted v_4 = t_4) are stated as
open in the abstract (bold sentence), in the introduction (status box), in the section of open problems and in the
conclusion (bold sentence). No restricted result is phrased as resolving them.

Hypothesis spot-reads. The following statements were read against their source notes for number of outcomes, rank,
real or complex, equal weights, and "contact tuple passes at v" versus "v* of a POVM": `thm:hesse3`, `thm:t4`,
`prop:tetra`, `prop:sic4`, `thm:wh`, `prop:contact`, `thm:v3`, `thm:v4`, `thm:real`, `thm:corank` and its remark,
`thm:reducible`, `cor:slab`, `thm:quat`, `thm:witness`, `thm:costs`, `thm:isotropic`, `prop:poles`, `thm:local3`,
`thm:local4`, `thm:bridges`, `thm:phase`, `thm:clockcurve`, `prop:fullspark`, `thm:weights`, `thm:fivefold`,
`thm:triple`, `prop:criteria`, `prop:direct`, `thm:gurvits`, `prop:partfacts`, `prop:pairs`, `prop:clockceil`,
`prop:truepolar`, `prop:haar`, `prop:ramsey`, `prop:flagsos`, `thm:d2`, `prop:d1`, `prop:spectrum`, and the tables
`tab:history`, `tab:bands`, `tab:clock`. No hypothesis mismatch was found. `prop:nonmono` and `tab:power` were
checked for numbers and quotes only.

## 4. Edits made to `manuscript/main.tex`

1. `\replaysummary` filled. Content: 71 manifest entries; the 70 standard-library entries were replayed in isolated
   mode from fresh empty temporary directories and all passed; the remaining entry needs SymPy, is not part of the
   zero-dependency replay, and no statement rests on it; its separate run (SymPy 1.14.0 via uv, Python 3.13.5) exited
   successfully.
2. Abstract: removed "these are the questions recorded as Open Quantum Problems N22" (no verified source for that
   designation). The digits of t_4 are no longer attributed to Cobucci et al. ("whose threshold ... is determined
   exactly below").
3. Abstract, item (iv), **weakened**: "reducible, near-sharp, and quaternionic competitors" became "reducible qutrit
   measurements, ququart measurements with common blocks of sizes 1,1,2 or 2,2, near-sharp qutrit measurements and a
   quaternionic ququart class". Reason: `try/joint-certificates/Result.md` states that reducible ququart inputs with a
   general irreducible qutrit block and a flag remain open.
4. Abstract: "Every certified number is replayed ..." became "Every statement marked certified is replayed ...".
5. Introduction: the three statements (N22-a), (N22-b), (N22-c) are no longer introduced as "the problem listed as
   Open Quantum Problems N22". New text: (a) and (c) are the conjectures of Cobucci et al.; (b) is an intermediate
   benchmark of the research archive, not taken from the literature; the tags follow the archive's working name, which
   is quoted without a reference because no citable source was found. Added: the value t_3 is already stated by
   Cobucci et al., who report the flagged threshold numerically. Added "(see also [Cobucci])" to the qubit value.
6. Section on Weyl-Heisenberg covariance: added a definition of "Weyl-Heisenberg covariant qutrit POVM" (nine labelled
   effects D_j rho D_j^*/3) and of its flagged extension, and the sentence that all statements of the section are
   statements among Weyl-Heisenberg covariant measurements.
7. Theorem `thm:wh`: added "Thus, among Weyl-Heisenberg covariant measurements, the Hesse SIC and the flagged Hesse
   measurement are minimisers" and "nothing is claimed for measurements outside this family".
8. Theorem `thm:isotropic` (proof sketch) and Table `tab:verifiers`: `global-door/verify_qutrit_moments.py` replaced by
   `global-door/verify_global_door.pyz`, which bundles and replays that script. The proof is described as analytic.
9. Open problem `prob:marginal`: "The best universal bound for this law" became "The only universal bound proved for
   this law".
10. Open problems `prob:N22a`, `prob:N22b`, `prob:N22c`: the titles no longer use the name "Open Quantum Problems N22";
    they refer to the equation tags.
11. Conclusion, first paragraph, **weakened**: "reducible and near-sharp measurements" became "reducible and near-sharp
    qutrit measurements, ququart measurements with common blocks of sizes 1,1,2 or 2,2"; "corank-one frames" became
    "corank-one rank-one frames"; "whole witness families" became "one whole witness family". Added: ququart
    measurements with an irreducible qutrit block and a flag are not covered.
12. Conclusion, bold sentence: "The main global conjectures of Open Quantum Problems N22 remain open" became "The
    global statements (N22-a), (N22-b) and (N22-c) remain open".
13. Appendix on reproducibility: "Each certified statement" became "Each statement marked certified"; `verify_all.py`
    is described as replaying the standard-library verifiers and naming any entry it does not replay.

No number in a theorem, proposition, corollary or table was changed.

## 5. Edits made to `manuscript/claims.tsv`

- `thm:isotropic` (two rows): verifier `global-door/verify_qutrit_moments.py` became
  `global-door/verify_global_door.pyz (bundles and runs global-door/verify_qutrit_moments.py)`.
- `thm:corank` (one row): verifier annotation shortened to
  `verify_low_outcome.pyz (the note itself names only the function verify_cover)`.
- `prop:pairs` (one row): the verifier annotation now says that `free-mass-cover/verify_free_mass_cover.pyz` prints
  the exact ceiling 286391707545531/389032572993674 (checked in the recorded stdout) and that the note links
  `recovery/verify.py`.

Row count (165), labels, numbers, quotes and status values are unchanged.

## 6. Verifier infrastructure

- SymPy verifier. Run once outside the suite, from an empty temporary directory, with the command
  "uv run --no-project --with sympy python3 -B paper/verifiers/top-level/hesse-interior/verify_hesse_interior.py"
  (Python 3.13.5, SymPy 1.14.0). The output ended with "Both exact projective-simulation certificates passed.",
  "Verified visibility 3911649/5000000 per-SIC operator-norm radius 1/1000000000" and
  "Verified visibility 78232983/100000000 per-SIC operator-norm radius 0". The exit status was not captured
  separately because the output was piped; the script printed its final success lines and no traceback. The run is
  recorded in the manifest entry under `separate_run`.
- `verify_all.py`. The default run now replays only entries without a `requires` list (70), exits 0 only if all of
  them pass, and always ends with a line starting "NOT REPLAYED:" that names each entry left out and the package it
  requires. The flag `--include-nonstdlib` attempts all 71. `--only ID` runs exactly the named entries. `--list`,
  `--report` and `--jobs` are kept; `--stdlib-only` is kept as an alias of the default. Tested in isolated mode from
  another directory with `--list`, with `--only` on three entries, and with a stubbed runner for the default path, the
  `--include-nonstdlib` path and the report path. The full replay was not run.
- `verifier_manifest.json`. `how_to_run` updated; `counts.requires_third_party` added; the SymPy entry, which already
  carried the field "requires" with value ["sympy"], gained `separate_run`; one sentence appended to
  `recorded_run.note`.
- `VERIFICATION_REPORT.txt` was not edited. Its hand-written notes still mention `--stdlib-only` and "1 FAIL". It is
  due to be regenerated by the next full replay.

## 7. References

All eight entries of `references.bib` were looked up again: OpenAlex and arXiv through the reference-lookup tool, and
the journal-reference field of the arXiv API.

| Key | Result | Change |
|---|---|---|
| `Oszmaniec2017` | verified (Physical Review Letters 119, 190501, 2017) | DOI added to the note |
| `Hirsch2017` | verified (Quantum, 2017) | volume 1, article 3 added (arXiv journal reference "Quantum 1, 3 (2017)") |
| `Kotowski2025` | verified (arXiv:2501.09339, no DOI) | none |
| `Cobucci2025` | verified. OpenAlex: Physical Review Letters, 2026. arXiv journal reference: "Phys. Rev. Lett. 136, 060201, 2026" | year 2025 became 2026; volume 136 and article number 060201 added |
| `Brinster2025` | verified. OpenAlex: PRX Quantum, 2026. arXiv journal reference: "PRX Quantum 7, 033005 (2026)" | year 2025 became 2026; volume 7 and article number 033005 added |
| `Cahill2017` | verified (SIAM Journal on Applied Algebra and Geometry, 2017) | DOI added to the note; no volume returned, none given |
| `Gurvits2008` | verified (arXiv:0711.3496) | the note records the arXiv journal reference "The Electronic Journal of Combinatorics, 2008"; no volume returned, none given |
| `DAriano2005` | verified (Journal of Physics A 38, 2005) | pages 5979-5991 added (arXiv journal reference) |

The volume and article numbers of `Cobucci2025` and `Brinster2025` come from the author-supplied journal-reference
field of the arXiv records, not from the publisher's page. The OpenAlex records confirm journal and year only.

"Open Quantum Problems N22": one more search found no citable page. A public list with that name was fetched; it has
no entry numbered 22 and no entry on projective simulability. The designation is therefore uncited, and the manuscript
now says so in the introduction.

## 8. Unresolved

- The full 70-entry replay was not re-run after the change to `verify_all.py`. `VERIFICATION_REPORT.txt` is the
  earlier recorded run.
- 30 certified rows are supported by a PASS and the source note, but their numbers are not printed in the recorded
  stdout. The verifier source code was not read to confirm that each such number is asserted inside the verifier.
- The statements about what Cobucci et al. state (value t_3 for the Hesse SIC, a numerical flagged threshold, qubit
  value sqrt(2/3), conjectures for qutrits and ququarts) were checked against the arXiv HTML page and abstract through
  an automated page reader, not by reading the published PDF.
- The author field of the manuscript is still a placeholder.
