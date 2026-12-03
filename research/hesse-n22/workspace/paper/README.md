# Certified bounds for projective simulability of depolarised qutrit and ququart measurements

This folder is a self-contained publication package: a manuscript, the standalone verifiers that replay its
certified statements, a manifest and replay script, a recorded replay report, reference copies of the source code,
and an audit.

## Overview

A POVM is projectively simulable if it is a classical mixture of projective measurements followed by classical
post-processing. For a POVM E on C^d, v*(E) is the largest visibility at which the depolarised POVM is projectively
simulable, and v_d is the infimum of v*(E) over all finite POVMs. Cobucci et al. (arXiv:2508.03652) conjectured that
the worst qutrit measurement is the Hesse SIC, with v* = t_3 = (1+4cos(pi/9))/6 (about 0.793128), and that the worst
ququart measurement is the Hesse SIC with an orthogonal flag, whose threshold t_4 is about 0.782330.

The manuscript reports what a research archive of proof notes and exact verifiers (the sibling folder `try/`) does
certify about these questions.

## Status: what is proved and what is open

**Open. The package does not resolve any of the three global statements.**

| Statement | Status |
|---|---|
| v_3 = t_3 for unrestricted qutrit POVMs | open |
| v_3 >= 3/4 for unrestricted qutrit POVMs | open |
| v_4 = t_4 for unrestricted ququart POVMs | open |

Certified for unrestricted measurements: 177/250 <= v_3 <= t_3 and 3/5 <= v_4 <= t_4. Nothing stronger.

Proved or certified, each for an explicitly restricted class:

- Exact thresholds of the Hesse SIC (t_3) and of the flagged Hesse measurement (t_4, root of an explicit irreducible
  sextic), and enclosures for tetrahedral landmarks and the ququart Weyl-Heisenberg SIC.
- Among Weyl-Heisenberg covariant qutrit POVMs the Hesse SIC is a minimiser, and among their flagged extensions the
  flagged Hesse measurement is a minimiser. Nothing is claimed outside this family.
- Stronger lower bounds for few-outcome, jointly real and corank-one rank-one measurements.
- Reducible qutrit POVMs, ququart POVMs with common blocks 1,1,2 or 2,2, near-sharp qutrit POVMs and one quaternionic
  ququart class lie strictly above the Hesse benchmarks. Ququart POVMs with an irreducible qutrit block and a flag are
  not covered.
- Local minimality of the Hesse and flagged Hesse measurements, with explicit (very small) radii.
- Obstructions: several natural proof strategies provably cannot reach 3/4. In particular a squared-determinant
  partition law is refuted, with exact bound 0.623243168 on one certified frame.

Floating-point search results appear in the manuscript only as "Numerical observation (floating point)" and are not
evidence of proof.

## Replay

One command, from any directory, standard library only:

```sh
python3 -IS paper/verify_all.py --jobs 4
```

- Replays the 70 manifest entries that need nothing beyond the Python standard library. Each verifier is run as
  `python3 -IS -B <file>` in a fresh empty temporary directory; its SHA-256 is checked against the manifest; exit
  status 0 and the expected key output line are required.
- Expected time: about 18 minutes with `--jobs 4` (recorded: 1077 s wall time on an Apple-silicon laptop, Python
  3.15.2). Without `--jobs` the verifiers run one at a time and the run takes correspondingly longer (the recorded sum
  of verifier times was 3368 s).
- The exit status is 0 only if all 70 pass. The last output line always starts with `NOT REPLAYED:`.
- Other options: `--list`, `--only ID` (repeatable), `--report FILE`, `--include-nonstdlib`.

**The SymPy exception.** One manifest entry, `top.hesse-interior.verify_hesse_interior.py`, needs the third-party
package SymPy. It is not part of the default run; the default run names it in its last line as not replayed.
`--include-nonstdlib` attempts it and reports FAIL if SymPy is not importable. It was run once separately:

```sh
uv run --no-project --with sympy python3 -B paper/verifiers/top-level/hesse-interior/verify_hesse_interior.py
```

from an empty directory (Python 3.13.5, SymPy 1.14.0). It printed "Both exact projective-simulation certificates
passed." and two "Verified visibility" lines. No statement of the manuscript rests on this verifier.

`VERIFICATION_REPORT.txt` is the recorded output of a full run. `verifier_manifest.json` lists all 71 entries with
hashes, commands, key output lines and the source note each one belongs to.

One verifier, `top.verify_five_global`, passes but itself prints "OPEN: surviving rank-one cells and mixed-rank
extremals." It is a partial certificate and is not cited by the manuscript.

## Theorem-to-verifier map

Paths are relative to this folder. Every verifier listed is one of the 70 standard-library entries.

| Label | Statement (one line) | Verifier |
|---|---|---|
| `thm:hesse3` | Hesse SIC has v* = t_3 = (1+4cos(pi/9))/6 | `verifiers/tilted-planted/verify_tilt.pyz`<br>`verifiers/variational/verify_variational.pyz` |
| `thm:t4` | Flagged Hesse has v* = t_4, the root of an explicit irreducible sextic in (0.78233002283305, 0.78233002283306) | `verifiers/top-level/verify_threshold.py` |
| `prop:tetra` | Flagged tetrahedra: 0.79845220447136... (d=3), 0.78558330492978... (d=4, also SIC_2 + SIC_2) | `verifiers/ququart-refutation-hunt/verify_ququart_hunt.pyz`<br>`verifiers/tilted-planted/verify_tilt.pyz` |
| `prop:sic4` | Ququart Weyl-Heisenberg SIC: v* in [0.825489, 0.825496] | `verifiers/ququart-refutation-hunt/verify_ququart_hunt.pyz` |
| `thm:wh` | Restricted: among Weyl-Heisenberg covariant qutrit POVMs v* >= t_3, and their flagged extensions have v* >= t_4 | `verifiers/top-level/verify_global.pyz` |
| `prop:contact` | Contact reduction to at most d^2 rays (analytic) | none (hand proof in the source note) |
| `thm:v3` | Unrestricted: v_3 >= 177/250 | `verifiers/qutrit-075/verify_qutrit_075.pyz` |
| `thm:v4` | Unrestricted: v_4 >= 3/5 | `verifiers/free-mass-cover/ququart/transfer/verify_transfer.pyz`<br>`verifiers/free-mass-cover/verify_free_mass_cover.pyz` |
| `thm:real` | Restricted: few-outcome qutrit POVMs (0.7583, 29/40, 0.71), jointly real (29/40 for d=3, 61/100 for d=4), three outcomes [0.8775, 0.8776051) | `verifiers/free-mass-cover/verify_free_mass_cover.pyz`<br>`verifiers/free-mass-cover/ladder/normalized-polar/verify_cost_ratios.pyz`<br>`verifiers/free-mass-cover/ququart/verify_spare.pyz`<br>`verifiers/joint-certificates/verify_joint_certificates.pyz` |
| `thm:corank` | Restricted: rank-one POVMs with d+1 outcomes have v* >= 41/50 (d=3), 4/5 (d=4) | `verifiers/top-level/verify_low_outcome.pyz` |
| `thm:reducible` | Restricted: reducible 1+2 qutrit POVMs at 793253/1000000; ququart blocks 1,1,2 at 782441/1000000 | `verifiers/reducible/verify_reducible.pyz` |
| `cor:slab` | Restricted: an effect of operator norm >= 1 - 3e-17 forces v* >= 793129/1000000 | `verifiers/reducible/verify_reducible.pyz` |
| `thm:quat` | Restricted: ququart 2+2 reducible 0.782441; antiunitary (J^2 = -I) class 0.784; cyclic three-outcome 0.79 | `verifiers/joint-certificates/verify_joint_certificates.pyz` |
| `thm:witness` | Witness family W_i = P_i + bI + gF, W_f = 0 has uniform visibility exactly t_4 | `verifiers/directional-selection/verify_directional_selection.pyz` |
| `thm:costs` | Contact tuples with rank-one costs pass at 4/sqrt(21) (d=3), 2087/2500 (d=4); isotropic costs at 19/25, 15863/20000 | `verifiers/directional-selection/verify_directional_selection.pyz` |
| `thm:isotropic` | Equal-trace isotropic costs pass at t_3, sharp at Hesse (analytic) | `verifiers/global-door/verify_global_door.pyz` |
| `prop:poles` | Sufficient conditions for a qutrit contact tuple to pass at 3/4 | `verifiers/qutrit-075/verify_qutrit_075.pyz` |
| `thm:local3` | Qutrit Hesse is a strict local minimum of v* modulo unitaries (radius 1e-60); splits; flagged tetrahedron | `verifiers/variational/verify_variational.pyz` |
| `thm:local4` | Flagged Hesse: every ten-outcome POVM within 1e-60 is simulable at t_4; splits into n <= 16 labels | `verifiers/top-level/verify_ridge.py`<br>`verifiers/top-level/verify_split.py` |
| `thm:bridges` | Two coupling bridges in d=4 stay above t_4 (T + t^2/25; 0.7851), with transverse neighbourhoods | `verifiers/ququart-refutation-hunt/verify_ququart_hunt.pyz` |
| `thm:phase` | Phased-SIC contact tuples pass at 3/4 for all costs (leakage <= 981/12500) | `verifiers/polar-majorant-075/verify_polar_majorant.pyz` |
| `thm:clockcurve` | Exact 84-clock visibility curve on phased SICs (minimum t_3) and a tube of radius 1/12000 at 3/4 | `verifiers/qutrit-clock-84-test/verify_clock_84.pyz` |
| `prop:fullspark` | Full-spark reduction for the 84-clock question (analytic) | none (hand proof in the source note) |
| `thm:weights` | Near-equal contact weights pass at 143/200 and 29/40; frame-excess conditions | `verifiers/qutrit-moment-profile/verify_moment_profile.pyz` |
| `thm:fivefold` | Fivefold trace gap, one-pivot, spectral-tail and weight-family results at 143/200 | `verifiers/qutrit-star-joint-0715/verify_star_joint_0715.pyz` |
| `thm:triple` | Sharp single-triple guarantee V(t); V(t) >= 3/4 iff t <= (sqrt(88)-1)/24 | `verifiers/qutrit-clock-rounding/verify_clock.pyz` |
| `prop:criteria` | Sharp one-triple pass criteria (D >= 7889/11264; sigma <= (39-6 sqrt(11))/64) | `verifiers/qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz` |
| `prop:direct` | An explicit non-Weyl-Heisenberg nine-outcome POVM is simulable at 817/1000; radius 1/50 at 3/4 | `verifiers/qutrit-clock-rounding/verify_clock.pyz` |
| `thm:gurvits` | Partition normaliser Z >= 4096/729; matrix-marginal reduction; determinant law >= 13 sqrt(3)/112 | `verifiers/qutrit-pair-library/verify_partitions.pyz`<br>`verifiers/qutrit-partition-lemma/verify_partition_lemma.pyz`<br>`verifiers/qutrit-d2-global/verify_d2_global.pyz` |
| `prop:partfacts` | Certified partition simulators on fixed frames and the matrix-weighted correction | `verifiers/qutrit-pair-library/verify_partitions.pyz`<br>`verifiers/qutrit-partition-lemma/verify_partition_lemma.pyz` |
| `prop:nonmono` | Isotropisation of costs can increase the visibility (0.798... versus 0.8796...) | `verifiers/structural/verify_structural.pyz` |
| `prop:pairs` | Pair bases on Hesse give exactly (1+sqrt(3))/4; fixed triple averages reach 0.736164 | `verifiers/qutrit-pair-library/verify_partitions.pyz`<br>`verifiers/free-mass-cover/verify_free_mass_cover.pyz`<br>`verifiers/joint-certificates/verify_joint_certificates.pyz` |
| `prop:clockceil` | 84-clock enclosures on fixed frames, lowest [0.762245, 0.763248]; 120-basis library <= 773759/1000000 on one frame | `verifiers/qutrit-clock-84-test/reducible-limit/verify_coupled.py`<br>`verifiers/qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz`<br>`verifiers/qutrit-pair-library/verify_partitions.pyz` |
| `prop:truepolar` | A frame defeating the polar basis of every triple at 0.793; 164 of 165 strict certificates on one tuple | `verifiers/free-mass-cover/verify_free_mass_cover.pyz`<br>`verifiers/joint-certificates/verify_joint_certificates.pyz` |
| `prop:haar` | Gibbs (< 0.515, < 0.699), Haar power-law (< 0.665) and harmonic ceilings on isotropic Hesse; Haar gives 3/10 universally | `verifiers/gibbs-weingarten/verify_gibbs.pyz`<br>`verifiers/qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz` |
| `prop:ramsey` | Ramsey counting gives no reduction of the frame space | `verifiers/qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz` |
| `prop:flagsos` | The scalar Flag-SOS relaxation cannot certify 0.670399 or more | `verifiers/flag-sos-engine-v2/verify_all_v2.pyz`<br>`verifiers/flag-sos-engine-v3/verify_flag_sos_v3.pyz` |
| `thm:d2` | Squared-determinant partition law refuted: visibility <= 0.623243168 on one certified frame | `verifiers/qutrit-d2-global/verify_d2_global.pyz` |
| `prop:d1` | Hesse is not a local minimum of the first-power determinant law; two certified frame thresholds | `verifiers/qutrit-partition-lemma/verify_partition_lemma.pyz` |
| `prop:spectrum` | Exact spectrum of the triple operator; [225/13, 225] at eta = 1/5 | `verifiers/qutrit-partition-proof/verify_partition_proof.pyz` |

`manuscript/claims.tsv` gives the same information per claim (165 rows) with the source note and a verbatim quote
from it. `AUDIT.md` records the audit of every formal statement.

## Building the PDF

```sh
cd paper/manuscript
tectonic --keep-logs --keep-intermediates main.tex
```

The PDF was built with tectonic (`/opt/homebrew/bin/tectonic`). There is no pdflatex or bibtex on the machine used, so
the build was not tested with a conventional TeX distribution. Current build: 24 pages, no errors, no undefined
references or citations, no overfull boxes.

## Layout

| Path | Content |
|---|---|
| `manuscript/main.tex`, `main.pdf` | the manuscript and its build |
| `manuscript/references.bib` | eight references, each with a comment stating how it was verified |
| `manuscript/claims.tsv` | 165 claims: label, claim, numbers, source file, verbatim quote, verifier, status (certified / analytic / float) |
| `verifiers/` | byte-identical copies of the standalone verifiers from `try/` (59 zip applications, 12 scripts) and their support files |
| `verifier_manifest.json` | 71 entries: path, hash, command, key output line, source note, requirements |
| `verify_all.py` | replay script (standard library only) |
| `VERIFICATION_REPORT.txt` | recorded replay output |
| `code/` | reference copies of the archive's source scripts with `code/INDEX.md`; not needed for replay |
| `AUDIT.md` | audit of statements, numbers and references, with the list of edits |
| `README.md` | this file |

## Notes and caveats

- **`try/` was not modified.** The source archive is read-only for this package. Verifiers were copied, not moved,
  and every copy has the same SHA-256 as its original (recorded in the manifest).
- **"Open Quantum Problems N22" is uncited.** The research archive uses this name for the problem, and the manuscript
  keeps the equation tags (N22-a), (N22-b), (N22-c). No citable public source for the designation was found, so the
  manuscript quotes it without a reference and attributes the conjectures to Cobucci et al. The 3/4 benchmark
  (N22-b) is an intermediate target of the archive, not a statement from the literature.
- **Verifiers check arithmetic.** They establish rational matrix inequalities, interval enclosures and polynomial
  identities. The steps from those finite checks to the stated theorems are hand arguments in the source notes.
- **Volume and article numbers** of the two 2026 journal references (Cobucci et al., Brinster et al.) come from the
  author-supplied journal-reference field of the arXiv records; journal and year are confirmed by OpenAlex.
- The author field of the manuscript is a placeholder.

## Corrections made in the final audit

Only corrections checked against the sources are listed; details are in `AUDIT.md`.

- A verifier named in the manuscript (`global-door/verify_qutrit_moments.py`) was not a manifest entry. It is bundled
  in and replayed by `global-door/verify_global_door.pyz`; the manuscript and `claims.tsv` now name that archive.
- Abstract and conclusion said that "reducible" measurements lie above the Hesse benchmarks. The sources cover
  reducible qutrit POVMs and ququart block structures 1,1,2 and 2,2 only; the wording was narrowed.
- The scope of the Weyl-Heisenberg result was made explicit ("among Weyl-Heisenberg covariant measurements").
- The name "Open Quantum Problems N22" is no longer presented as a published problem listing.
- Two references were updated from year 2025 to their 2026 journal data.
- `verify_all.py` no longer reports the SymPy-dependent entry as a failure of the zero-dependency suite; it names it
  as not replayed.
