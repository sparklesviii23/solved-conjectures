# Code index

Reference copies of the source scripts of the archive (`try/`), grouped by area with the original relative layout.
These files are **not** needed to replay the certificates: the standalone verifiers are in `../verifiers/` and are driven by `../verify_all.py`.
The "third-party (direct imports)" column lists the non-standard-library packages a file imports itself (NumPy, SciPy, CVXPY, Clarabel, cma, highspy, mpmath, SymPy). "none (direct)" means the file imports only the standard library and local modules; those local modules may still import third-party packages. None of these scripts was re-run when this folder was assembled.
Many scripts expect their original sibling data files (JSON / NPZ / logs), which are not copied here; paths below are relative to `try/` in the archive and to `paper/code/` in this package (files directly in `try/` are under `top-level/`).

Columns: *role* is a mechanical classification by file name and imports; *description* is the first paragraph of the module docstring (or, when there is none, the leading comment and the top-level definitions); *bundled in* lists standalone verifier archives that contain a byte-identical copy of the file.

Copied: 568 source files (.py, .cpp, .hpp, Makefile). Not copied: data, logs, notes, `.pyz` archives (those are in `../verifiers/`), `__pycache__`.
Source files skipped for size (> 5 MB): none.

Not included: `try/qutrit-four-mechanisms/`. That folder was created in the archive on 2026-11-30 while this package was being assembled (work in progress: loose `verify_track1.py`, `verify_polarization.py`, `check_track3.py`, no note citing a replay entry point yet, no `.pyz`); it is outside the snapshot inventoried here.

## Areas

- [top-level](#top-level) (31 files)
- [auxiliary-helstrom](#auxiliary-helstrom) (11 files)
- [compressed-dual](#compressed-dual) (9 files)
- [cost-weighted](#cost-weighted) (4 files)
- [directional-selection](#directional-selection) (10 files)
- [flag-sos-engine](#flag-sos-engine) (4 files)
- [flag-sos-engine-v2](#flag-sos-engine-v2) (25 files)
- [flag-sos-engine-v3](#flag-sos-engine-v3) (26 files)
- [free-mass-cover](#free-mass-cover) (29 files)
- [gibbs-weingarten](#gibbs-weingarten) (16 files)
- [global-door](#global-door) (13 files)
- [joint-certificates](#joint-certificates) (21 files)
- [low-outcome](#low-outcome) (3 files)
- [niche-chain-test](#niche-chain-test) (2 files)
- [planted-hybrid](#planted-hybrid) (14 files)
- [polar-majorant-075](#polar-majorant-075) (15 files)
- [polar-repair](#polar-repair) (17 files)
- [ququart-refutation-hunt](#ququart-refutation-hunt) (26 files)
- [qutrit-075](#qutrit-075) (55 files)
- [qutrit-075-direct](#qutrit-075-direct) (13 files)
- [qutrit-clock-84-test](#qutrit-clock-84-test) (38 files)
- [qutrit-clock-rounding](#qutrit-clock-rounding) (6 files)
- [qutrit-d2-global](#qutrit-d2-global) (12 files)
- [qutrit-moment-profile](#qutrit-moment-profile) (19 files)
- [qutrit-overlap-push](#qutrit-overlap-push) (4 files)
- [qutrit-pair-library](#qutrit-pair-library) (6 files)
- [qutrit-partition-lemma](#qutrit-partition-lemma) (31 files)
- [qutrit-partition-proof](#qutrit-partition-proof) (7 files)
- [qutrit-ramsey-harmonic](#qutrit-ramsey-harmonic) (27 files)
- [qutrit-star-joint-0715](#qutrit-star-joint-0715) (35 files)
- [reducible](#reducible) (7 files)
- [structural](#structural) (7 files)
- [tilted-planted](#tilted-planted) (12 files)
- [variational](#variational) (13 files)

## top-level

**Supports:** Scripts directly in try/: exact flagged-Hesse threshold (Exact-threshold.md), ridge neighbourhood (Ridge-local.md), independent splits (Independent-splits.md), Weyl-Heisenberg global certificate (WH-global-certificate.md), master dual/ladder/lift/volume constructions (Master-*.md), mixed bridge, PGM door, directional costs/operator, dual weighted polar, four-draw primal (wall4_*), five-outcome global (five_*).

**Source note:** `try/*.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `directional_operator_scan.py` | numerical search / proposal | Finite diagnostic for conditional error operators; NumPy only. | numpy | - |
| `five_cell_search.py` | numerical search / proposal | (no docstring) Defines: target, pack | cvxpy, numpy | - |
| `five_node_check.py` | exact / support module | Replay the rational ternary simulators on one two-angle family. | none (direct) | verify_five_global.pyz |
| `five_partition.py` | exact / support module | Six-coordinate shape cover, including its exact residual polytope volume. | none (direct) | verify_five_global.pyz |
| `five_pinch.py` | exact / support module | A rational zero-SDP sufficient test using any rank-one orthogonal basis. | none (direct) | verify_five_global.pyz |
| `five_shape_scout.py` | numerical search / proposal | (no docstring) Top-level script. | cvxpy, numpy | - |
| `master_dual.py` | exact / support module | Exact checks for the corrected dual, greedy threshold, and plane compression. | none (direct) | tilted-planted/verify_tilt.pyz; verify_directional.pyz; verify_dual_polar.pyz (+4 more) |
| `master_ladder.py` | exact / support module | Exact cyclic-family ONB certificates, using only the Python standard library. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+11 more) |
| `master_lift.py` | exact / support module | Exact scalar and WH-incidence certificates for Master-lift.md. | none (direct) | verify_master_global.pyz |
| `master_volume.py` | exact / support module | Zero-dependency arithmetic checks for Master-volume.md. Run without -O. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+3 more) |
| `mixed_diagnostic.py` | numerical search / proposal | Reproducible numerical selector diagnostic. Requires NumPy. No proof uses its scores. | numpy | - |
| `pgm_balance.py` | exact / support module | Exact positive-weight test and isolating boxes in three-label determinant scaling. | none (direct) | verify_operator.pyz; verify_pgm.pyz |
| `pgm_search.py` | numerical search / proposal | Numerical fixed-frame adversaries and PGM trials. Requires NumPy, SciPy and CVXPY. | cvxpy, numpy, scipy | - |
| `verify_directional.py` | exact check | Exact numerical and polynomial checks for Directional-costs.md. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz; compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz (+12 more) |
| `verify_dual_polar.py` | exact check | Exact volume-polar certificates. Python standard library only. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz; compressed-dual/verify_compressed.pyz; cost-weighted/verify_cost_weighted.pyz (+7 more) |
| `verify_five_global.py` | exact check | Exact partial five-outcome coverage. A successful run prints OPEN. | none (direct) | verify_five_global.pyz |
| `verify_global.py` | exact check | Global WH cover and universal simulator certificates. Python standard library only. | none (direct) | verify_global.pyz |
| `verify_hesse_interior.py` | exact check | Verify the constants in the Hesse interior certificate using exact arithmetic. | sympy | - |
| `verify_mixed.py` | exact check | Rational certificates for Mixed-bridge.md. Standard library only. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+7 more) |
| `verify_operator.py` | exact check | Exact arithmetic checks for Directional-operator.md. Python standard library. | none (direct) | verify_operator.pyz |
| `verify_pgm.py` | exact check | Standalone exact checks for the unit-trace selector. See PGM-door.md. | none (direct) | verify_operator.pyz; verify_pgm.pyz |
| `verify_ridge.py` | exact check | Exact endpoint and Jacobian checks. Python 3 standard library only. | none (direct) | - |
| `verify_split.py` | exact check | Exact endpoint and Jacobian checks. Python 3 standard library only. | none (direct) | - |
| `verify_threshold.py` | exact check | Python 3 standard library. Run without -O. All comparisons use integers. | none (direct) | compressed-dual/verify_compressed.pyz; directional-selection/verify_directional_selection.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz (+11 more) |
| `verify_wall4.py` | exact check | Rational certificates for Four-draw-primal.md. Requires only the standard library. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+4 more) |
| `wall4_algebra.py` | exact / support module | Exact small-frame checks for the exterior-product calculation in dimension four. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+3 more) |
| `wall4_cut_search.py` | numerical search / proposal | (no docstring) Defines: mats, row | numpy, scipy | - |
| `wall4_fibre.py` | exact / support module | Replay the rational ternary simulators on one two-angle family. | none (direct) | verify_wall4.pyz |
| `wall4_fibre_search.py` | numerical search / proposal | (no docstring) Defines: target, pack | cvxpy, numpy | - |
| `wall4_five_search.py` | numerical search / proposal | (no docstring) Top-level script. | cvxpy, numpy | - |
| `wall4_ququart_search.py` | numerical search / proposal | (no docstring) Defines: cost | numpy, scipy | - |

## auxiliary-helstrom

**Supports:** Anti-ray planting with an arbitrary auxiliary POVM; exact Helstrom dual and certified ceilings of the anti-ray branch.

**Source note:** `try/auxiliary-helstrom/Auxiliary-Helstrom.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `auxiliary-helstrom/build.py` | packaging / fixture build | (no docstring) Top-level script. | none (direct) | - |
| `auxiliary-helstrom/check.py` | exact check | (no docstring) Defines: run | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz |
| `auxiliary-helstrom/extra_checks.py` | exact / support module | Additional algebra for the certificates and selectable auxiliary effects. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz |
| `auxiliary-helstrom/finalists.py` | exact / support module | (no docstring) Defines: flaggedhesse, main | none (direct) | - |
| `auxiliary-helstrom/middle.py` | exact / support module | Exact middle-band finalist checks; no semidefinite solver is needed. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz |
| `auxiliary-helstrom/propose.py` | numerical search / proposal | Propose lower certificates; only replay.py and its dependencies are trusted. | none (direct) | - |
| `auxiliary-helstrom/replay.py` | exact / support module | Fixed-point complex matrix balls. Radii are upper bounds in spectral norm. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz; tilted-planted/verify_tilt.pyz |
| `auxiliary-helstrom/search.py` | numerical search / proposal | Numerical contact diagnostic. SDP values here are proposals. | cvxpy, numpy | - |
| `auxiliary-helstrom/structured.py` | exact / support module | One-parameter contact families; minima on this grid are diagnostic. | none (direct) | - |
| `auxiliary-helstrom/theory.py` | exact / support module | Root isolation, algebraic support certificates and universal inequalities. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz |
| `auxiliary-helstrom/walk.py` | exact / support module | Seeded minimization of the three numerical support objectives. | none (direct) | - |

## compressed-dual

**Supports:** Contact costs for recursive planting and one-column switches; unrestricted visibility table in d=3,4.

**Source note:** `try/compressed-dual/Compressed-dual.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `compressed-dual/build.py` | packaging / fixture build | Bundle the exact checks and fixed upstream algebra, without numerical packages. | none (direct) | - |
| `compressed-dual/contact_search.py` | numerical search / proposal | Convex cost search with exact-contact parametrization and labeled support cuts. | cvxpy, numpy, scipy | - |
| `compressed-dual/frame_walk.py` | numerical search / proposal | Numerical contact search. Frames move on the complex Stiefel manifold. Each LP uses finite PSD cost generators. Binary and polar responses give cuts. Floating-point results are diagnostics only. | numpy, scipy | - |
| `compressed-dual/moments.py` | exact / support module | Exact partial-trace / symmetric-extension composition on matrix units. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz |
| `compressed-dual/rank_search.py` | numerical search / proposal | (no docstring) Defines: model | numpy, scipy | - |
| `compressed-dual/ranked.py` | exact / support module | Certify a fixed convex combination of all-label and one-column pivot inequalities. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz |
| `compressed-dual/switch.py` | exact / support module | Cubic certificate for the fixed recovery score coupled to an overlap-weighted pivot switch. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `compressed-dual/tetra.py` | exact / support module | Exact and outward-rounded checks for the eight-contact union optimum. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz |
| `compressed-dual/verify.py` | exact check | Replay with python3 -IS verify_compressed.pyz from any directory. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz |

## cost-weighted

**Supports:** Cost-weighted pivots and the contact anisotropy bridge.

**Source note:** `try/cost-weighted/Cost-weighted.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `cost-weighted/algebra.py` | exact / support module | Exact auxiliary identities for the cost-pivot and middle-band calculations. | none (direct) | cost-weighted/verify_cost_weighted.pyz |
| `cost-weighted/build.py` | packaging / fixture build | (no docstring) Top-level script. | none (direct) | - |
| `cost-weighted/diagnostic.py` | exact / support module | Finite-dimensional identities and exact benchmark enclosures. | none (direct) | cost-weighted/verify_cost_weighted.pyz |
| `cost-weighted/verify.py` | exact check | Exact rational replay of the cost-weighted pivot and anisotropy estimates. | none (direct) | cost-weighted/verify_cost_weighted.pyz |

## directional-selection

**Supports:** Sharp flagged-Hesse witness theorem (worst visibility over a four-dimensional witness family); four-dimensional pole, tilted selection, six-ray weights.

**Source note:** `try/directional-selection/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `directional-selection/replay.py` | exact / support module | Run the included exact arithmetic checks with isolated standard-library Python. | none (direct) | directional-selection/verify_directional_selection.pyz |
| `directional-selection/verify_four_pure.py` | exact check | Exact scalar checks in the four-dimensional three-ray selection proof. | none (direct) | directional-selection/verify_directional_selection.pyz |
| `directional-selection/anisotropy/verify_pole.py` | exact check | Exact scalar comparisons and symbolic certificates for the pure-pole theorem. | none (direct) | directional-selection/verify_directional_selection.pyz |
| `directional-selection/ququart/check_flag_offsets.py` | exact check | Exact rectangular bounds for adaptive flag tilts at the flagged Hesse threshold. | none (direct) | directional-selection/verify_directional_selection.pyz |
| `directional-selection/ququart/check_generic.py` | exact check | Exact full-dimensional simplices of rank-one contact effects in d=3,4. | none (direct) | directional-selection/verify_directional_selection.pyz |
| `directional-selection/ququart/verify_tilt.py` | exact check | Exact rational rectangular interval calculations on the smallest singular value. | none (direct) | directional-selection/verify_directional_selection.pyz |
| `directional-selection/strict-gap/check_qutrit.py` | exact check | Check a physical qutrit contact and all of its labeled projective roofs over Q. | none (direct) | directional-selection/verify_directional_selection.pyz; joint-certificates/verify_joint_certificates.pyz |
| `directional-selection/strict-gap/propose_example.py` | numerical search / proposal | Create upper-roof proposals; check_qutrit.py verifies them using only rationals. | numpy | - |
| `directional-selection/weights/shape.py` | exact / support module | Pure integer interval proof of a three-overlap robust-triple estimate. | none (direct) | directional-selection/verify_directional_selection.pyz; qutrit-075/poles/verify_poles.pyz |
| `directional-selection/weights/verify_weights.py` | exact check | Arithmetic checks for the six-label, arbitrary-isotropic-trace theorem. | none (direct) | directional-selection/verify_directional_selection.pyz |

## flag-sos-engine

**Supports:** First flag-SOS engine (C++ SDP driver plus exact rational verifier) for the qutrit flag-SOS dual infeasibility certificate.

**Source note:** `try/flag-sos-engine/ (Makefile; no prose note)`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `flag-sos-engine/Makefile` | exact / support module | Build and test recipe. | none (direct) | - |
| `flag-sos-engine/flag_sos_engine.cpp` | engine (C++) | flag_sos_engine.cpp Fast C++17 (Apple Accelerate / LAPACK+BLAS) S_n x U(3)-invariant Matrix Flag Algebra & Trace-SOS Proof Engine for the Qutrit (d = 3) Hesse Conjecture Contact-Tuple System. Build on macOS (Apple Accelerate): ... | C++17 compiler + LAPACK/BLAS | - |
| `flag-sos-engine/gen_real_moments.py` | numerical search / proposal | (no docstring) Defines: mat_mul, mat_tr, outer, unit, rand_unitary, compute_moments | none (direct) | - |
| `flag-sos-engine/verify_flag_sos.py` | exact check | Standalone, zero-dependency Python 3 exact-rational verifier for the Qutrit (d=3) Hesse Conjecture Flag-SOS dual infeasibility certificate (certificate.json). | none (direct) | - |

## flag-sos-engine-v2

**Supports:** Flag-SOS v2: unrestricted qutrit bound v3 >= 0.6707351564; recovery and polar checks; pseudo-Hesse exclusion.

**Source note:** `try/flag-sos-engine-v2/Flag-SOS-v2.md, Recovery-and-polar.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `flag-sos-engine-v2/adjugate_polar.py` | exact / support module | Local cubic lift and an exact Hesse check independent of the rational majorant. | none (direct) | flag-sos-engine-v2/verify_recovery_v2.pyz |
| `flag-sos-engine-v2/bundle_all.py` | packaging / fixture build | Build a portable archive of the exact v2 proof and relaxation replays. | none (direct) | - |
| `flag-sos-engine-v2/bundle_pseudo_hesse.py` | packaging / fixture build | Package the exact pseudomoment replay as an isolated, stdlib-only app. | none (direct) | - |
| `flag-sos-engine-v2/bundle_recovery.py` | packaging / fixture build | Bundle the inherited simulator positivity proof and the new exact certificates. | none (direct) | - |
| `flag-sos-engine-v2/check_model_v2.py` | exact check | Evaluate the exact model's equalities and PSD blocks on archived contacts. | numpy | - |
| `flag-sos-engine-v2/check_polar_tuples.py` | exact check | Numerical diagnostics of the exact majorization on available physical tuples. | numpy | - |
| `flag-sos-engine-v2/flag_sos_engine.cpp` | engine (C++) | (no leading comment) C++ source, includes: Accelerate/Accelerate.h, algorithm, chrono, cmath, iomanip, iostream, stdexcept, string | C++17 compiler + LAPACK/BLAS | - |
| `flag-sos-engine-v2/legacy_ipm.hpp` | engine (C++) | v1 reduced SDP and predictor-corrector solver, adapted for affine constants. | C++17 compiler + LAPACK/BLAS | - |
| `flag-sos-engine-v2/legacy_model.py` | exact / support module | Exact v1 model builder, copied from the archived verifier for v2 reuse. | none (direct) | flag-sos-engine-v2/verify_all_v2.pyz; flag-sos-engine-v2/verify_pseudo_hesse.pyz; flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v2/model_v2.py` | exact / support module | Exact affine moment models for normalized dimension-three contact tuples. | none (direct) | flag-sos-engine-v2/verify_all_v2.pyz; flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v2/optimize_pivots.py` | numerical search / proposal | Numerical proposals only; ordered_pivots.py certifies after rationalization. | cvxpy, numpy | - |
| `flag-sos-engine-v2/optimize_ranked.py` | numerical search / proposal | Numerical multiplier proposals for the exact grouped certificate. | numpy, scipy | - |
| `flag-sos-engine-v2/ordered_pivots.py` | exact / support module | Exact ordered-switch proof with separate rank tilts and Parseval caps. | none (direct) | flag-sos-engine-v2/verify_recovery_v2.pyz |
| `flag-sos-engine-v2/polar_cut.py` | exact / support module | Exact triple-polynomial polar majorant on the qutrit Hesse frame. | none (direct) | flag-sos-engine-v2/verify_pseudo_hesse.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz |
| `flag-sos-engine-v2/polar_trace.py` | exact / support module | Three-label conditional volume-polynomial envelope for canonical polar costs. | none (direct) | flag-sos-engine-v2/verify_recovery_v2.pyz |
| `flag-sos-engine-v2/pseudo_hesse.py` | exact / support module | Exact Q(sqrt(3)) feasible moment assignment for the SDP at visibility 3/4. | none (direct) | flag-sos-engine-v2/verify_pseudo_hesse.pyz |
| `flag-sos-engine-v2/ranked_gain.py` | exact / support module | Exact qutrit grouped curvature and ordered-switch Bernstein certificate. | none (direct) | flag-sos-engine-v2/verify_recovery_v2.pyz |
| `flag-sos-engine-v2/replay_progression.py` | exact / support module | Convert the archived numerical lower-end dual at each stage and certify its score. | none (direct) | flag-sos-engine-v2/verify_all_v2.pyz |
| `flag-sos-engine-v2/solve_v2.py` | exact / support module | Run the Accelerate feasibility solver against the exact Python model. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v2/solve_weight_branches.py` | exact / support module | Solve and verify a finite cover of the mean-label-weight interval. | none (direct) | - |
| `flag-sos-engine-v2/trace_constraints.py` | numerical search / proposal | Exact coefficients and numerical realization of three-label trace cuts. | numpy | - |
| `flag-sos-engine-v2/triple_lift.py` | numerical search / proposal | Pointwise three-label failure lift and the existential purity-hull constraint. | numpy | - |
| `flag-sos-engine-v2/tuple_checks.py` | numerical search / proposal | Soundness replay on the available archived qutrit contacts and exact frames. | numpy | - |
| `flag-sos-engine-v2/verify_flag_sos_v2.py` | exact check | Check exact primal and dual evidence for the fixed Flag-SOS v2 model. | none (direct) | flag-sos-engine-v2/verify_all_v2.pyz; flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v2/original-tests/test_real_tuples.py` | exact / support module | Independent, zero-dependency Python 3 contact-tuple generator and soundness validation suite for the d=3 Qutrit Hesse Flag-SOS SDP engine. | none (direct) | - |

## flag-sos-engine-v3

**Supports:** Flag-SOS v3: unrestricted qutrit floor 26833/40000 = 0.670825 by partition in the physical trace ratio.

**Source note:** `try/flag-sos-engine-v3/Flag-SOS-v3.md, ADAPTIVE.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `flag-sos-engine-v3/adaptive_tree.cpp` | engine (C++) | (no leading comment) C++ source, includes: array, cerrno, cmath, condition_variable, cstdio, cstring, deque, fcntl.h | C++17 compiler | - |
| `flag-sos-engine-v3/boundary_law.py` | exact / support module | Select nonuniform one-body laws by exact recovery and trace-range filters. | none (direct) | - |
| `flag-sos-engine-v3/bundle_v3.py` | packaging / fixture build | Package v3 tree and pinned-primal replays as a dependency-free zipapp. | none (direct) | - |
| `flag-sos-engine-v3/certify_pin_grid.py` | exact / support module | Rationalize and replay the 20 negative pinned probes at visibility 13/20. | none (direct) | - |
| `flag-sos-engine-v3/conditional_proof.py` | exact / support module | Independent exact scalar cover for the ordered-switch and Gram/recovery portfolio. | none (direct) | - |
| `flag-sos-engine-v3/extended_diagnostic.py` | exact / support module | Larger McCormick diagnostic with every represented one-label mean. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/factorization_defects.py` | exact / support module | Measure exact remaining factorization defects in a pinned primal witness. | none (direct) | - |
| `flag-sos-engine-v3/generate_structural_gate.py` | numerical search / proposal | Export branch moments of the 200 archived contacts for isolated replay. | numpy | - |
| `flag-sos-engine-v3/law_verify.py` | exact / support module | Exact independence audit relative to a finite rational single-label law. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/model_v3.py` | exact / support module | Exact rational independent-draw envelopes for the v2 contact moment model. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/pin_boundary.py` | exact / support module | Try exact four-coordinate primal witnesses from an open adaptive leaf. | none (direct) | - |
| `flag-sos-engine-v3/pinned_diagnostic.py` | exact / support module | Fast numerical probes with exact rational pinned coefficients. | none (direct) | - |
| `flag-sos-engine-v3/pinned_grid.py` | exact / support module | Deterministic trial grid and standalone rational separator replay. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/propose_conditional.py` | numerical search / proposal | Propose rank-tilt parameters on a trace-ratio interval using a cone program. | cvxpy, numpy | - |
| `flag-sos-engine-v3/propose_purity.py` | numerical search / proposal | Propose rank-tilt parameters on a trace-ratio interval using a cone program. | cvxpy, numpy | - |
| `flag-sos-engine-v3/propose_ratio.py` | numerical search / proposal | Propose rank-tilt parameters on a trace-ratio interval using a cone program. | cvxpy, numpy | - |
| `flag-sos-engine-v3/purity_ratio.py` | exact / support module | Independent exact scalar cover for the ordered-switch and Gram/recovery portfolio. | none (direct) | - |
| `flag-sos-engine-v3/ratio_proof.py` | exact / support module | Independent exact scalar cover for the ordered-switch and Gram/recovery portfolio. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/replay_selected_pins.py` | exact / support module | Project selected solver iterates onto all rational affine faces and check feasibility. | none (direct) | - |
| `flag-sos-engine-v3/run_adaptive.py` | exact / support module | Build and run the 12-worker adaptive search with exact leaf closure. | none (direct) | - |
| `flag-sos-engine-v3/single_draw.py` | exact / support module | Pin exact one-body laws and every representable disconnected product. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/spectral_diagnostic.py` | exact / support module | Optional spectral localizers coupling the costs of two labels. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/strengthened_single_draw.py` | exact / support module | Probe exact one-body laws with the cost-overlap spectral localizers. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/structural_gate.py` | exact / support module | Independently evaluate the v3 structural inequalities on archived contacts. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |
| `flag-sos-engine-v3/switched_envelope.py` | exact / support module | Optional exact switched-column inequalities in minimum-trace normalization. | none (direct) | - |
| `flag-sos-engine-v3/verify_v3.py` | exact check | Replay exact box partitions and Flag-SOS leaf certificates. | none (direct) | flag-sos-engine-v3/verify_flag_sos_v3.pyz |

## free-mass-cover

**Supports:** Unrestricted projective simulation in dimensions three and four: free-mass cover, fixed-frame Gram ceiling and pair cover (7/10), ladder and normalized-polar extensions, recovery / conditional pair (141/200), ququart spare and transfer.

**Source note:** `try/free-mass-cover/Result.md and sub-notes`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `free-mass-cover/build.py` | packaging / fixture build | Build the two standalone verification archives from checked source and data. | none (direct) | - |
| `free-mass-cover/fixedframe/build.py` | packaging / fixture build | Package the exact replay and the data it consumes. | none (direct) | - |
| `free-mass-cover/fixedframe/compare_propose.py` | numerical search / proposal | Propose the 165 rational roofs for the .821 comparison on the (0,4,5) orbit. | cvxpy, numpy | - |
| `free-mass-cover/fixedframe/descent.py` | numerical search / proposal | Adversarial diagnostic. Every accepted move is reevaluated by the full slot SDP. | numpy, scipy | - |
| `free-mass-cover/fixedframe/propose.py` | numerical search / proposal | Numerical proposal of rational qutrit mixtures. Run verify.py to certify outputs. | cvxpy, numpy, scipy | - |
| `free-mass-cover/fixedframe/reject_propose.py` | numerical search / proposal | Rationalize the full dual proposal at the irregular nine-ray saddle endpoint. | numpy, scipy | - |
| `free-mass-cover/fixedframe/saddle.py` | numerical search / proposal | Full physical ternary support optimization and fractional Helstrom updates. | numpy, scipy | - |
| `free-mass-cover/fixedframe/verify.py` | exact check | Check free-mass qutrit covers with complex integer arithmetic. Stdlib only. | none (direct) | free-mass-cover/fixedframe/verify_fixed_frame.pyz |
| `free-mass-cover/fixedframe/gram/build.py` | packaging / fixture build | Package both exact conditional-rule obstructions. | none (direct) | - |
| `free-mass-cover/fixedframe/gram/deleted.py` | exact / support module | Exact physical nine-ray obstructions to two classes of fixed triple averages. | none (direct) | free-mass-cover/fixedframe/gram/verify_gram_ceiling.pyz; qutrit-075-direct/verify_075_direct.pyz; qutrit-075/independent/verify_fixture.pyz (+1 more) |
| `free-mass-cover/fixedframe/gram/verify.py` | exact check | Exact best-single-triple cap for the ten-coefficient Gram conditional family. | none (direct) | free-mass-cover/fixedframe/gram/verify_gram_ceiling.pyz |
| `free-mass-cover/fixedframe/paircover/accept.py` | exact / support module | Verify a floating proposal, then save only its exact rational knots and coefficients. | none (direct) | - |
| `free-mass-cover/fixedframe/paircover/build.py` | packaging / fixture build | Build and replay the exact rational normalized-minimum profiles. | none (direct) | - |
| `free-mass-cover/fixedframe/paircover/verify.py` | exact check | Exact proof of a normalized-minimum band using exchange-symmetric pair potentials. | none (direct) | free-mass-cover/fixedframe/paircover/verify_pair_cover.pyz; free-mass-cover/ququart/transfer/verify_transfer.pyz; free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz (+3 more) |
| `free-mass-cover/fixedframe/polar/verify_true_polar.py` | exact check | True unitary polar threshold on a flagged tetrahedron, including singular triples. | none (direct) | free-mass-cover/verify_free_mass_cover.pyz |
| `free-mass-cover/ladder/verify_equal_weights.py` | exact check | Rational interval bounds for canonical four-ray subsets in tight qutrit frames. | none (direct) | free-mass-cover/ladder/verify_ladder_results.pyz |
| `free-mass-cover/ladder/verify_four_labels.py` | exact check | All qutrit POVMs with four reports, via three-outcome and four-ray branches. | none (direct) | free-mass-cover/ladder/verify_ladder_results.pyz |
| `free-mass-cover/ladder/verify_ladder.py` | exact check | Exact qutrit Hesse support size and lower-visibility radii. Python stdlib only. | none (direct) | free-mass-cover/ladder/verify_ladder_results.pyz |
| `free-mass-cover/ladder/verify_rare_labels.py` | exact check | Rare-label deletion given exact survivor trace intervals. | none (direct) | free-mass-cover/ladder/verify_ladder_results.pyz |
| `free-mass-cover/ladder/verify_six_rays.py` | exact check | Uniform four-subset whitening bounds for six equal qutrit frame weights. | none (direct) | free-mass-cover/ladder/verify_ladder_results.pyz |
| `free-mass-cover/ladder/verify_whitening.py` | exact check | Exact scalar bounds for deleting one ray in any five-contact qutrit frame. | none (direct) | free-mass-cover/ladder/verify_ladder_results.pyz |
| `free-mass-cover/ladder/normalized-polar/verify_pair_obstruction.py` | exact check | Exact two-type obstruction to the scalar polar row relaxation at .71. | none (direct) | - |
| `free-mass-cover/ququart/verify.py` | exact check | Verify the flagged-Hesse deletion obstruction and its physical repair. | none (direct) | free-mass-cover/ququart/verify_ququart.pyz |
| `free-mass-cover/ququart/verify_spare.py` | exact check | Check the cost-dependent spare label and the universal ququart visibility. | none (direct) | free-mass-cover/ququart/verify_spare.pyz |
| `free-mass-cover/ququart/transfer/build.py` | packaging / fixture build | Package the ququart transfer proof and its complete qutrit dependency. | none (direct) | - |
| `free-mass-cover/ququart/transfer/verify.py` | exact check | Rational verification of ququart cost tests transferred from the qutrit bound. | none (direct) | free-mass-cover/ququart/transfer/verify_transfer.pyz |
| `free-mass-cover/recovery/verify.py` | exact check | Exact collision-recovery certificate. Source tree or bundled archive, Python -IS. | none (direct) | free-mass-cover/recovery/verify_recovery.pyz |
| `free-mass-cover/recovery/conditional-pair/build.py` | packaging / fixture build | Bundle exact qutrit row profiles, coverage tests, and the ternary positivity proof. | none (direct) | - |
| `free-mass-cover/recovery/conditional-pair/conditional.py` | exact / support module | Exact per-pivot qutrit polar inequalities. Uses only Python's standard library. | none (direct) | free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz; qutrit-075/independent/verify_independent.pyz; qutrit-075/verify_qutrit_075.pyz |

## gibbs-weingarten

**Supports:** Finite-temperature Gibbs and Haar power-law projective simulation; negative thresholds on the isotropic Hesse contact.

**Source note:** `try/gibbs-weingarten/Gibbs-Weingarten.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `gibbs-weingarten/design_caps.py` | exact / support module | Certified finite-design tests and a weight-independent isotropic Gibbs cap. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/hesse_laplace.py` | exact / support module | Exact U(3) Hesse Laplace and derivative via conditional sphere moments. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/hesse_power.py` | exact / support module | Exact Hesse isotropic power-law thresholds via two conditional spherical integrals. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/analytic/invariants.py` | exact / support module | Exact U(3) orthogonal-column moments from traces of ordered matrix words. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/analytic/obstructions.py` | exact / support module | Exact rational arithmetic for the explicit dual and primal obstructions. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/audit/fixtures_exact.py` | exact / support module | Algebraic finite contacts and canonical repairs of decimal proposals. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/audit/gibbs_interval.py` | exact / support module | Independent dyadic enclosures for finite Haar Gibbs integrals. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/audit/pack_verifier.py` | exact / support module | Build the single-file verifier from the current evaluator shortlist. | none (direct) | - |
| `gibbs-weingarten/audit/power_audit.py` | exact / support module | Exact checks on the Haar trace-invariant evaluator. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/audit/refined_upper.py` | numerical search / proposal | Conditional interlacing and fixed-basis spectral upper bounds. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/audit/replay.py` | exact / support module | Standalone finite Gibbs and power-law audit entry point. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/evaluator/canonical_dual.py` | exact / support module | Exact finite obstruction for the two specified dual power-law weight laws. | none (direct) | gibbs-weingarten/verify_gibbs.pyz |
| `gibbs-weingarten/evaluator/evaluate.cpp` | engine (C++) | (no leading comment) C++ source, includes: Accelerate/Accelerate.h, algorithm, array, atomic, cmath, complex, cstdint, exception | C++17 compiler + LAPACK/BLAS | - |
| `gibbs-weingarten/evaluator/fixtures.py` | numerical search / proposal | Export archived contacts and reproducible adversarial families for the C++ runner. | numpy | - |
| `gibbs-weingarten/evaluator/points.py` | numerical search / proposal | Export independent Owen-style LMS+shift scrambled Sobol nets. | scipy | - |
| `gibbs-weingarten/evaluator/summarize.py` | exact / support module | Select held-out finalists and summarize empirical contact floors. | none (direct) | - |

## global-door

**Supports:** Low-dimensional isotropic contact families: complementary subsets, icosahedron exact visibility, sharp qutrit isotropic theorem, overlapping triples, SIC exchange.

**Source note:** `try/global-door/*.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `global-door/overlap_gate.py` | exact / support module | Exact seven- and eight-ray overlapping-triple certificates. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/replay.py` | exact / support module | Replay the project certificates from a standalone zipapp. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/verify_icosahedron.py` | exact check | Six icosahedral axes, arithmetic in Q(phi), phi^2=phi+1. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/verify_qutrit_moments.py` | exact check | Exact scalar proof checks for the analytic tensor contractions. | none (direct) | directional-selection/verify_directional_selection.pyz; global-door/verify_global_door.pyz |
| `global-door/verify_selection.py` | exact check | Exact spectral-selection certificates. Python 3 standard library. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/descent/verify_sparsification.py` | exact check | Exact arithmetic for the tetrahedron-times-identity witness calculation. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/descent/verify_transfer.py` | exact check | Exact elementary enclosures for the conditional flagged lift. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/geometry/propose.py` | numerical search / proposal | (no docstring) Defines: complex_matrix, propose, run | numpy, scipy | - |
| `global-door/geometry/sharp_pencil.py` | exact / support module | Exact Hesse support from the one-parameter pencil. Standard library only. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/geometry/triple_pencil.py` | exact / support module | Rational planar certificate for the 3-column Hesse support test, including ties. | none (direct) | global-door/verify_global_door.pyz |
| `global-door/sic/propose.py` | numerical search / proposal | Numerical proposals for exact Hesse single-ray replacements. | none (direct) | - |
| `global-door/sic/propose_path.py` | numerical search / proposal | Generate primal proposals for the single-ray replacement path. | none (direct) | - |
| `global-door/sic/verify_exchange.py` | exact check | Exact finite mixture and open patch tests for qutrit SIC frame exchanges. | none (direct) | global-door/sic/verify_exchange.pyz |

## joint-certificates

**Supports:** The 165 joint certificates: one-survivor, qutrit structure (ternary, covariant four), refinements, ququart two-qubit blocks and spin, star simulators.

**Source note:** `try/joint-certificates/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `joint-certificates/replay.py` | exact / support module | Run all arithmetic checks for the simultaneous-certificate attack. | none (direct) | joint-certificates/verify_joint_certificates.pyz |
| `joint-certificates/one-survivor/verify.py` | exact check | One rational, irreducible qutrit tuple makes exactly 164 of 165 roofs fail. | none (direct) | joint-certificates/verify_joint_certificates.pyz |
| `joint-certificates/ququart/assemble_cs.py` | exact / support module | Combine the previously archived proposals and the new contraction repairs. | none (direct) | - |
| `joint-certificates/ququart/cs_cone.py` | exact / support module | Integer contraction check with room for the exact endpoint marginal correction. | none (direct) | joint-certificates/ququart/verify_two_blocks.pyz |
| `joint-certificates/ququart/propose_cs.py` | numerical search / proposal | Generate candidate coefficients for the simultaneous qubit-block construction. | clarabel, numpy, scipy | - |
| `joint-certificates/ququart/refine_cs.py` | numerical search / proposal | Propose rational coefficients on the six half-step fold nodes and planar edges. | none (direct) | - |
| `joint-certificates/ququart/replay_cs.py` | exact / support module | Launch the exact verifier from isolated extracted files. | none (direct) | joint-certificates/ququart/verify_two_blocks.pyz |
| `joint-certificates/ququart/verify_cs.py` | exact check | Replay the two-qubit-block simulation with exact integer and interval arithmetic. | none (direct) | joint-certificates/ququart/verify_two_blocks.pyz |
| `joint-certificates/ququart/verify_spin.py` | exact check | Exact scalar checks for quaternionic ququart POVMs. Standard library only. | none (direct) | joint-certificates/verify_joint_certificates.pyz |
| `joint-certificates/qutrit-moments/ceiling.py` | exact / support module | Finite exact dual bound for this specific ternary-average proof on Hesse. | none (direct) | free-mass-cover/fixedframe/gram/verify_gram_ceiling.pyz; joint-certificates/qutrit-moments/verify_star_simulators.pyz |
| `joint-certificates/qutrit-moments/check.py` | exact check | Exact rational Gram and shared-trace checks. Run without -O from any directory. | none (direct) | free-mass-cover/fixedframe/gram/verify_gram_ceiling.pyz; free-mass-cover/fixedframe/paircover/verify_pair_cover.pyz; free-mass-cover/ladder/normalized-polar/verify_cost_ratios.pyz (+11 more) |
| `joint-certificates/qutrit-moments/fit.py` | numerical search / proposal | Generate candidate coefficients; only the independent exact checker proves them. | numpy, scipy | - |
| `joint-certificates/qutrit-moments/fit_ceiling.py` | numerical search / proposal | Find exact-eligible scalar tests limiting the residual-average certificate on Hesse. | numpy, scipy | - |
| `joint-certificates/qutrit-moments/fit_ququart.py` | numerical search / proposal | Numerical proposal only, including centered two-edge trees. | numpy, scipy | - |
| `joint-certificates/qutrit-moments/fit_stars.py` | numerical search / proposal | Numerical proposal only, including centered two-edge trees. | numpy, scipy | - |
| `joint-certificates/qutrit-structure/propose_ternary.py` | numerical search / proposal | Construct SOCP proposals; verification only needs the standard library. | cvxpy, numpy | - |
| `joint-certificates/qutrit-structure/verify_covariant_four.py` | exact check | Two rational Fourier tilts and one qubit branch cover all rank-two seeds. | none (direct) | joint-certificates/verify_joint_certificates.pyz |
| `joint-certificates/qutrit-structure/verify_ternary.py` | exact check | All three-outcome qutrit POVMs at visibility 351/400. Standard library. | none (direct) | free-mass-cover/verify_free_mass_cover.pyz; joint-certificates/verify_joint_certificates.pyz |
| `joint-certificates/refinements/frame.py` | exact / support module | Rational data defining two qubit refinements on overlapping qutrit planes. | none (direct) | joint-certificates/verify_joint_certificates.pyz |
| `joint-certificates/refinements/propose.py` | numerical search / proposal | Generate numerical proposals for the common fixed portion of the simulators. | cvxpy, numpy | - |
| `joint-certificates/refinements/verify_refinements.py` | exact check | A uniform exact projective simulation of two independently variable binary POVMs. | none (direct) | joint-certificates/verify_joint_certificates.pyz |

## low-outcome

**Supports:** Source of verify_low_outcome.pyz: corank-one POVMs (d+1 labels) at 41/50 (d=3) and 4/5 (d=4) and two low-trace extensions.

**Source note:** `try/Low-outcome-global.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `low-outcome/__main__.py` | exact check | Check the complete corank-one covers using exact integer/rational arithmetic. | none (direct) | verify_five_global.pyz; verify_low_outcome.pyz; verify_wall4.pyz |
| `low-outcome/extra.py` | exact / support module | Rational checks for the lifting and low-trace estimates. | none (direct) | verify_five_global.pyz; verify_low_outcome.pyz; verify_wall4.pyz |
| `low-outcome/gram.py` | exact / support module | Exact Bernstein certificates for the Gram-weighted ternary simulator. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+10 more) |

## niche-chain-test

**Supports:** Horn / median cubic diagnostics (negative side test).

**Source note:** `try/niche-chain-test/Verdict.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `niche-chain-test/cubics.py` | exact / support module | Fast Hesse diagnostic for Gram interlacing and finite free convolution. | none (direct) | - |
| `niche-chain-test/horn.py` | numerical search / proposal | Numerical fast fail for the dimension-three Horn relaxation on Hesse. | numpy, scipy | - |

## planted-hybrid

**Supports:** Planted lines and volume-polar hybrid: unrestricted bounds .67049760 (d=3) and .56097364 (d=4); 52 certificate frames.

**Source note:** `try/planted-hybrid/Planted-hybrid.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `planted-hybrid/adversary.py` | exact / support module | Search a genuine union support ceiling on complex Parseval frames. | none (direct) | - |
| `planted-hybrid/build_verifier.py` | packaging / fixture build | Package local certificates and the fixed algebraic dependencies from the prior replay. | none (direct) | - |
| `planted-hybrid/check_frames.py` | exact check | Integer and rational certificates for adaptive planted and union measurements. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz; compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz (+3 more) |
| `planted-hybrid/geometry.py` | exact / support module | Rigorous bounds for the finite volume-polar protocol, using integer pencils. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz; compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz (+3 more) |
| `planted-hybrid/pure_scout.py` | numerical search / proposal | Continuous qutrit planted support, smoothed for frame proposals only. | scipy | - |
| `planted-hybrid/search.py` | numerical search / proposal | Column generation over labeled bases. Floating-point output only proposes certificates. | highspy, scipy | - |
| `planted-hybrid/symmetric_upper.py` | exact / support module | (no docstring) Defines: run | none (direct) | - |
| `planted-hybrid/symmetry.py` | exact / support module | Permutations induced by the Hesse Clifford and tetrahedral rotation groups. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz |
| `planted-hybrid/tetra_twirl.py` | numerical search / proposal | Refine the two-tetrahedron pure lower certificate using both active moment coordinates. | scipy | - |
| `planted-hybrid/theorems.py` | exact / support module | Algebraic checks for the planted construction, contact example and symmetric floors. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz |
| `planted-hybrid/trace_split.py` | exact / support module | Unchanged binary score combined with a planted line and a switched column. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz |
| `planted-hybrid/upper_proposals.py` | numerical search / proposal | (no docstring) Defines: hermpack, run | cvxpy | - |
| `planted-hybrid/verify_planted.py` | exact check | Run from an empty directory with python3 -IS /path/to/verify_planted.pyz. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz |
| `planted-hybrid/wh_search.py` | numerical search / proposal | (no docstring) Defines: bounds, run | cvxpy, scipy | - |

## polar-majorant-075

**Supports:** Qutrit volume-polar majorant and unrestricted visibility sweep; gap-free bound 177/250; construction and obstruction.

**Source note:** `try/polar-majorant-075/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `polar-majorant-075/build.py` | packaging / fixture build | Build a deterministic isolated zip application, copying the unchanged baseline. | none (direct) | - |
| `polar-majorant-075/main.py` | exact / support module | Standalone exact archive replay for the equal-weight polar majorant. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/construction/verify_construction.py` | exact check | Exact checks for the universal polynomial and its Hesse scores. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/obstruction/control.py` | exact / support module | All-minimum Hesse control. Run under python3 -IS. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/obstruction/verify_obstruction.py` | exact check | Rational certificates for two local volume-polar majorant obstructions. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/profiles/accept_high.py` | exact / support module | Round high-trace proposals and retain only intervals checked exactly. | none (direct) | - |
| `polar-majorant-075/profiles/audit.py` | exact / support module | Replay the archived theorem and the new exact trace ranges from archive bytes. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/profiles/collision.py` | exact / support module | Exact low-minimum bands from a distinguished contact and collision mass. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/profiles/fit_collision.py` | numerical search / proposal | Propose rational collision rows. The replay uses collision.py alone. | numpy, scipy | - |
| `polar-majorant-075/profiles/fit_high.py` | numerical search / proposal | Run targeted high-trace fits using the archived proposal engine. | none (direct) | - |
| `polar-majorant-075/profiles/joint.py` | exact / support module | Sound row-moment and conditional pair/plant surplus consumer for common input data. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/spectral/contract.py` | exact / support module | Aggregate equal-polar certificate in pair data only. Normalize each nonzero cost by its own trace. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/spectral/envelope.py` | exact / support module | Equal-weight qutrit polar bound at v=3/4. All scalars use rational fixed-point intervals. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/spectral/parseval.py` | exact / support module | Formal scalar checks underlying the dimension-three Parseval contractions. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |
| `polar-majorant-075/spectral/phase.py` | exact / support module | Exact constants for the entire equal-weight, phased nine-ray family at 3/4. | none (direct) | polar-majorant-075/verify_polar_majorant.pyz |

## polar-repair

**Supports:** Volume-polar bases with binary repair; unrestricted constants in d=3 and d=4.

**Source note:** `try/polar-repair/Polar-repair.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `polar-repair/adversarial.py` | exact / support module | Local complex Stiefel search minimizing a support upper bound, then testing every default. | none (direct) | - |
| `polar-repair/assess.py` | exact / support module | (no docstring) Top-level script. | none (direct) | - |
| `polar-repair/block_repair.py` | numerical search / proposal | Optimize a pool of qutrit projective measurements with a planted contact line. | scipy | - |
| `polar-repair/bundle_upper.py` | packaging / fixture build | Refine all-pair upper proposals using grouped polar support cuts. | none (direct) | - |
| `polar-repair/canonical_cut.py` | exact / support module | Find two separating half-lines per default for the one-variable canonical test. | none (direct) | - |
| `polar-repair/canonical_search.py` | numerical search / proposal | Minimize the fixed-assignment visibility by local moves on Parseval frames. | none (direct) | - |
| `polar-repair/certgen.py` | exact / support module | Sparse column generation for lower/upper proposals, independently checked by frame_replay. | none (direct) | - |
| `polar-repair/dual_search.py` | numerical search / proposal | Smooth support-function minimization; raw spectra only generate certificates. | scipy | - |
| `polar-repair/frame_replay.py` | exact / support module | Rigorous bounds for the finite volume-polar protocol, using integer pencils. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+1 more) |
| `polar-repair/hermitian_data.py` | exact / support module | Round Hermitian upper-certificate arrays with exact conjugate symmetry. | none (direct) | - |
| `polar-repair/pair_repair.py` | exact / support module | Build feasible all-pairs protocols and reserve a small star for exact repair. | none (direct) | - |
| `polar-repair/pair_upper.py` | exact / support module | (no docstring) Defines: run | none (direct) | - |
| `polar-repair/refine.py` | numerical search / proposal | Generate certificates using smoothing for screening and a restricted-response SDP. | none (direct) | - |
| `polar-repair/smooth_pair_upper.py` | exact / support module | Generate upper witnesses for large all-pair instances. | none (direct) | - |
| `polar-repair/stress.py` | numerical search / proposal | Numerical stress tests; spectra and solver optima are diagnostics. | cvxpy, numpy, scipy | - |
| `polar-repair/trace_recovery.py` | exact / support module | Exact optimization of the guaranteed binary recovery over trace ratios and masses. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+1 more) |
| `polar-repair/verify_repair.py` | exact check | Check the polar repair results using only exact integers and rational intervals. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+1 more) |

## ququart-refutation-hunt

**Supports:** Ququart flagged-Hesse refutation hunt: no certified POVM below the flagged-Hesse root; continuous exclusions on structured families.

**Source note:** `try/ququart-refutation-hunt/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `ququart-refutation-hunt/cert/adversarial.py` | numerical search / proposal | Independent floating-point adversarial separation. Requires NumPy. | numpy | - |
| `ququart-refutation-hunt/cert/binary_exact.py` | exact / support module | Exact inertia checks for the two-label spectral separation formula. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/cert/build_sic4.py` | packaging / fixture build | Generate exact-checkable SIC4 fixtures from the numerical LP and small SDPs. | cvxpy, numpy | - |
| `ququart-refutation-hunt/cert/build_verifier.py` | packaging / fixture build | Build the standalone exact replay from the current certificate files. | none (direct) | - |
| `ququart-refutation-hunt/cert/exact_candidate.py` | exact / support module | Validate exact finite primal simulators and global matrix-majorant certificates. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/cert/fit_rotations.py` | numerical search / proposal | Numerical proposal for exact projective simulators along the coherent pair rotation. | numpy, scipy | - |
| `ququart-refutation-hunt/cert/fit_tetra_rotations.py` | numerical search / proposal | Generate the direct-sum tetrahedron bridge fixtures for rotations_exact. | numpy | - |
| `ququart-refutation-hunt/cert/hesse_audit.py` | numerical search / proposal | Build the archived sharp Hesse witness for the independent numerical audit. | numpy | - |
| `ququart-refutation-hunt/cert/hesse_landmark.py` | exact / support module | Python 3 standard library. Run without -O. All comparisons use integers. | none (direct) | compressed-dual/verify_compressed.pyz; directional-selection/verify_directional_selection.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz (+11 more) |
| `ququart-refutation-hunt/cert/rationalize_primal.py` | numerical search / proposal | Generate an exact primal certificate from a numerical LP and exact input effects. | numpy | - |
| `ququart-refutation-hunt/cert/rotations_exact.py` | exact / support module | Integer arithmetic replay for coherent rotations, including interpolation. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/cert/sic4_exact.py` | exact / support module | Rational interval SIC4 calibration with exact basis and matrix checks. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/cert/sic4_replay.py` | numerical search / proposal | Weyl–Heisenberg reduced numerical LP for the ququart SIC calibration. | numpy, scipy | - |
| `ququart-refutation-hunt/cert/tetra_landmarks.py` | exact / support module | Exact outward rational brackets for the tetrahedral calibration proofs. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/cert/transport.py` | exact / support module | Exact two-sided bounds on two irreducible ququart deformations of flagged Hesse. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/families/a5_moment.py` | numerical search / proposal | Stabilizer-moment column generation for the unweighted 12-ray A5 orbit. | numpy, scipy | - |
| `ququart-refutation-hunt/families/certify_structured.py` | numerical search / proposal | Certify structured samples with rational simulators and transported exact witnesses. | numpy | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/families/rational_frame.py` | numerical search / proposal | Exact Gaussian-rational Cayley charts for reproducible Parseval surrogates. | numpy | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/families/run_structured.py` | numerical search / proposal | Screen reproducible ququart families with the hunt's column-generation oracle. | numpy, scipy | - |
| `ququart-refutation-hunt/families/structured_frames.py` | numerical search / proposal | Reproducible rank-one ququart families for numerical exploration. | numpy | - |
| `ququart-refutation-hunt/families/verify_structure.py` | exact check | Check exact irreducibility, extremality and basis partitions used in Structured-d4.md. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |
| `ququart-refutation-hunt/search/calibrate.py` | numerical search / proposal | Replay analytical landmark seeds and independently search their witnesses. | numpy | - |
| `ququart-refutation-hunt/search/oracle.py` | numerical search / proposal | Column generation for projective simulability (numerical, dimensions 3 and 4). | numpy, scipy | - |
| `ququart-refutation-hunt/search/tighten.py` | numerical search / proposal | Re-fit selected proposals and take a best response to the newly learned witness. | numpy | - |
| `ququart-refutation-hunt/search/unconstrained.py` | numerical search / proposal | Reproducible exploratory ququart search, with no float-only certificates. | numpy | - |
| `ququart-refutation-hunt/search/mixed-exact/mixed_extremal.py` | exact / support module | Exact certificates for three mixed-rank extremal ququart POVMs. | none (direct) | ququart-refutation-hunt/verify_ququart_hunt.pyz |

## qutrit-075

**Supports:** Every finite qutrit POVM is projectively simulable at v = 177/250 = 0.708; default/independent/pair/poles/tails/triples/transport profile fits.

**Source note:** `try/qutrit-075/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-075/build.py` | packaging / fixture build | Build a self-contained replay of the strongest gap-free qutrit bounds. | none (direct) | - |
| `qutrit-075/ranges.py` | exact / support module | Summarize accepted certificate ranges without running the fitting software. | none (direct) | - |
| `qutrit-075/replay.py` | exact / support module | Replay a snapshot from an empty working directory and publish its complete log. | none (direct) | - |
| `qutrit-075/run.py` | exact / support module | Replay integer and rational certificates. Run as a zipapp with python3 -IS. | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/default/accept.py` | exact / support module | (no docstring) Defines: accept | none (direct) | - |
| `qutrit-075/default/coefficients.py` | exact / support module | (no docstring) Top-level script. | none (direct) | - |
| `qutrit-075/default/fit.py` | numerical search / proposal | (no docstring) Defines: basis, fit | numpy, scipy | - |
| `qutrit-075/default/verify_default.py` | exact check | Distinguished minimum-label row and pair certificate. | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/independent/build_fixture.py` | packaging / fixture build | (no docstring) Top-level script. | none (direct) | - |
| `qutrit-075/independent/build_profiles.py` | packaging / fixture build | Bundle only exact profiles and the arithmetic needed to replay them. | none (direct) | - |
| `qutrit-075/independent/fit_pinch.py` | numerical search / proposal | (no docstring) Defines: basis, fit | numpy, scipy | - |
| `qutrit-075/independent/fixture.py` | exact / support module | Exact check of the upgraded conditional pair on the archived physical tuple. | none (direct) | qutrit-075/independent/verify_fixture.pyz |
| `qutrit-075/independent/physical_scout.py` | numerical search / proposal | Search a fixed physical frame for failure of the specified averaged tests. | cvxpy, numpy, scipy | - |
| `qutrit-075/independent/pinching.py` | exact / support module | Rational pair polygons with binary trace-norm pinching and Givens cuts. | none (direct) | qutrit-075/independent/verify_independent.pyz; qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/independent/refine.py` | numerical search / proposal | Refine an exact bilinear profile while preserving every original potential. | none (direct) | - |
| `qutrit-075/independent/round_profile.py` | exact / support module | Rationalize fitted tables for independent exact checking. | none (direct) | - |
| `qutrit-075/independent/verify_independent.py` | exact check | Exact per-pivot qutrit polar inequalities. Uses only Python's standard library. | none (direct) | qutrit-075/independent/verify_independent.pyz; qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/moments/fit_mixed.py` | numerical search / proposal | Numerical profiles for the old strategy. The rational checker performs acceptance. | numpy, scipy | - |
| `qutrit-075/moments/fit_moments.py` | numerical search / proposal | Numerical profiles for the old strategy. The rational checker performs acceptance. | numpy, scipy | - |
| `qutrit-075/pair/ablation.py` | exact / support module | Find rational counterexamples to two fixed-profile polar pair inequalities. | none (direct) | - |
| `qutrit-075/pair/build.py` | packaging / fixture build | Bundle the verified Givens bands as a zero-dependency zipapp. | none (direct) | - |
| `qutrit-075/pair/fit.py` | numerical search / proposal | (no docstring) Defines: basis, fit | numpy, scipy | - |
| `qutrit-075/pair/optimal.py` | exact / support module | Exact per-pivot qutrit Givens inequalities. Uses only Python's standard library. | none (direct) | qutrit-075/pair/verify_pair_075.pyz; qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/pair/pairs.py` | exact / support module | Exact proof of a normalized-minimum band using exchange-symmetric pair potentials. | none (direct) | free-mass-cover/fixedframe/paircover/verify_pair_cover.pyz; free-mass-cover/ququart/transfer/verify_transfer.pyz; free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz (+3 more) |
| `qutrit-075/pair/round_profile.py` | exact / support module | Rationalize exploratory fit data and retain a profile only after exact verification. | none (direct) | - |
| `qutrit-075/pair/star_base.py` | exact / support module | Exact rational Gram and shared-trace checks. Run without -O from any directory. | none (direct) | free-mass-cover/fixedframe/gram/verify_gram_ceiling.pyz; free-mass-cover/fixedframe/paircover/verify_pair_cover.pyz; free-mass-cover/ladder/normalized-polar/verify_cost_ratios.pyz (+11 more) |
| `qutrit-075/pair/stretch.py` | exact / support module | Try a fresh exact band using existing rational Givens potentials. | none (direct) | - |
| `qutrit-075/pair/research/locate_71_rejection.py` | exact / support module | Expose the exact pointwise test at one rejected pair of the .71 trial. | none (direct) | - |
| `qutrit-075/poles/__main__.py` | exact check | (no docstring) Top-level script. | none (direct) | qutrit-075/poles/verify_poles.pyz |
| `qutrit-075/poles/equal_volume.py` | exact / support module | Integer Bernstein replay of the archived equal-trace volume inequality. | none (direct) | qutrit-075/poles/verify_poles.pyz |
| `qutrit-075/poles/shape.py` | exact / support module | Pure integer interval proof of a three-overlap robust-triple estimate. | none (direct) | directional-selection/verify_directional_selection.pyz; qutrit-075/poles/verify_poles.pyz |
| `qutrit-075/poles/verify_poles.py` | exact check | Rational and outward interval checks for the qutrit pole exclusions. | none (direct) | qutrit-075-direct/verify_075_direct.pyz; qutrit-075/poles/verify_poles.pyz |
| `qutrit-075/poles/verify_shapes.py` | exact check | Arithmetic checks for the six-label, arbitrary-isotropic-trace theorem. | none (direct) | qutrit-075/poles/verify_poles.pyz |
| `qutrit-075/refined/accept.py` | exact / support module | (no docstring) Defines: accept | none (direct) | - |
| `qutrit-075/refined/fit_refined.py` | numerical search / proposal | Numerical profiles for the old strategy. The rational checker performs acceptance. | numpy, scipy | - |
| `qutrit-075/refined/refined.py` | numerical search / proposal | Exact per-pivot qutrit polar inequalities. Uses only Python's standard library. | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/tails/collision_fit.py` | numerical search / proposal | Fit supporting inequalities to the contact collision mass (proposal only). | numpy, scipy | - |
| `qutrit-075/tails/explore.py` | numerical search / proposal | Propose rational coefficients for the two-variable moment majorant. | numpy, scipy | - |
| `qutrit-075/tails/verify_collision.py` | exact check | (no docstring) Defines: verify_band | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/tails/verify_directional.py` | exact check | Exact rational verification of the symmetric compression in its eigenbasis. | none (direct) | - |
| `qutrit-075/tails/verify_mixed.py` | exact check | A joint trace and mean-anisotropy certificate at v=3/4. | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/tails/verify_tail.py` | exact check | Visibility-specific low-trace test, using the trace-dependent collision moment. | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/transport/accept_refit.py` | exact / support module | (no docstring) Defines: accept | none (direct) | - |
| `qutrit-075/transport/accept_slope.py` | exact / support module | (no docstring) Defines: accept | none (direct) | - |
| `qutrit-075/transport/fit_warm.py` | numerical search / proposal | Numerical profiles for the old strategy. The rational checker performs acceptance. | numpy, scipy | - |
| `qutrit-075/transport/lift.py` | exact / support module | Retarget an accepted rational profile, then verify every inequality again. | none (direct) | - |
| `qutrit-075/transport/refit.py` | numerical search / proposal | Numerical profiles for the old strategy. The rational checker performs acceptance. | numpy, scipy | - |
| `qutrit-075/transport/slope.py` | exact / support module | Exact per-pivot qutrit polar inequalities. Uses only Python's standard library. | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/transport/stretch.py` | exact / support module | Try new endpoints for an existing exact table, with a fresh full proof. | none (direct) | - |
| `qutrit-075/transport/transport.py` | exact / support module | Check whether existing rational profiles survive an increase in visibility. | none (direct) | - |
| `qutrit-075/transport/upper.py` | exact / support module | Exact proof of a normalized-minimum band using exchange-symmetric pair potentials. | none (direct) | qutrit-075/verify_qutrit_075.pyz |
| `qutrit-075/transport/warmstart.py` | numerical search / proposal | (no docstring) Defines: initial | numpy | - |
| `qutrit-075/triples/fit_joint.py` | numerical search / proposal | (no docstring) Defines: basis, fit | numpy, scipy | - |
| `qutrit-075/triples/simulator.py` | exact / support module | Linear dependence of the distinct-report simulator on its ten coefficients. | none (direct) | - |
| `qutrit-075/triples/validate.py` | exact / support module | (no docstring) Defines: check | none (direct) | - |

## qutrit-075-direct

**Supports:** Direct attack on the unrestricted qutrit 3/4 bound (open): blocks and coupling inequalities, minimax certificate on the hardest frame.

**Source note:** `try/qutrit-075-direct/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-075-direct/build.py` | packaging / fixture build | Build a self-contained deterministic, standard-library zip application. | none (direct) | - |
| `qutrit-075-direct/main.py` | exact / support module | Run all new certificates under isolated, no-site Python. | none (direct) | qutrit-075-direct/verify_075_direct.pyz |
| `qutrit-075-direct/blocks/reducible_qutrit.py` | exact / support module | Qutrit-only replay adapted from try/reducible/verify.py. | none (direct) | qutrit-075-direct/verify_075_direct.pyz |
| `qutrit-075-direct/blocks/verify_blocks.py` | exact check | Exact qutrit visibility-3/4 branch predicates over Gaussian rationals. | none (direct) | qutrit-075-direct/verify_075_direct.pyz |
| `qutrit-075-direct/coupling/identities.py` | exact / support module | Formal integer coefficient checks; conjugates of scalar variables are independent symbols. | none (direct) | qutrit-075-direct/verify_075_direct.pyz |
| `qutrit-075-direct/coupling/verify_coupling.py` | exact check | Rational interval checks for the directional pair-cost envelope at v=3/4. | none (direct) | qutrit-075-direct/verify_075_direct.pyz |
| `qutrit-075-direct/fixture/cover.py` | exact / support module | Positive mixture certificates for arbitrary costs on a fixed contact frame. | none (direct) | qutrit-075-direct/verify_075_direct.pyz |
| `qutrit-075-direct/fixture/fit_cover.py` | numerical search / proposal | Fit nonnegative B1/B2 mixtures. Only cover.py accepts an exact certificate. | cvxpy, numpy, scipy | - |
| `qutrit-075-direct/fixture/make.py` | numerical search / proposal | Freeze a numerical search tuple into integer rays and independent polar proposals. | numpy | - |
| `qutrit-075-direct/fixture/minimax.py` | numerical search / proposal | Fit both sides of the fixed-frame B1/B2 minimax problem, for exact replay. | cvxpy, numpy, scipy | - |
| `qutrit-075-direct/fixture/replay.py` | exact / support module | Exact volume-polar and fixed-default, optimized pair replay at v=3/4. | none (direct) | qutrit-075-direct/verify_075_direct.pyz; qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-075-direct/fixture/wh_search.py` | numerical search / proposal | Targeted floating-point search over Weyl covariant nine-ray contact costs at 3/4. | numpy, scipy | - |
| `qutrit-075-direct/search/adversarial.py` | numerical search / proposal | Numerical nine-contact portfolio search at visibility 3/4. | clarabel, numpy, scipy | - |

## qutrit-clock-84-test

**Supports:** The 84 qutrit clock bases at visibility 3/4: primal/dual certificates, sub-Hesse search, reducible-limit record frames, clock theory.

**Source note:** `try/qutrit-clock-84-test/Result.md, reducible-limit/Reducible-limit.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-clock-84-test/cert/build_archive.py` | packaging / fixture build | Build the standalone certificate zip application with stable metadata. | none (direct) | - |
| `qutrit-clock-84-test/cert/generate_primal.py` | numerical search / proposal | Produce candidate rational records for independent verification. | numpy, scipy | - |
| `qutrit-clock-84-test/cert/generate_rescue.py` | numerical search / proposal | Fit a rational rescue proposal on the same center as the clock-only dual. | numpy, scipy | - |
| `qutrit-clock-84-test/cert/verify_coarse_roof.py` | exact check | Exact score bound and rescue for the coarsened clock library. | none (direct) | - |
| `qutrit-clock-84-test/cert/verify_primal.py` | exact check | Rational replay of local 84-clock primal certificates. | none (direct) | qutrit-clock-84-test/verify_clock_84.pyz; qutrit-d2-global/verify_d2_global.pyz; qutrit-pair-library/verify_partitions.pyz (+2 more) |
| `qutrit-clock-84-test/cert/verify_rescue.py` | exact check | Verify a pair-plane rescue on the exact center of the clock-only dual. | none (direct) | qutrit-clock-84-test/verify_clock_84.pyz; qutrit-pair-library/verify_partitions.pyz |
| `qutrit-clock-84-test/reducible-limit/chk.py` | numerical search / proposal | (no docstring) Defines: build | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/coarse.py` | numerical search / proposal | Visibility LP for libraries of projective measurements with elements of any rank, and the mixing-oblivious (coarse) library at reducible frames. | numpy, scipy | - |
| `qutrit-clock-84-test/reducible-limit/core.py` | numerical search / proposal | (no docstring) Defines: hvec, clock_basis, vis, projs, full_vis | numpy, scipy | - |
| `qutrit-clock-84-test/reducible-limit/coupled.py` | numerical search / proposal | Coupled first-order limit model at a two-pair collision (Pair-tangents.md): one splitting direction per pair fixes all its clocks through M_q(d). | numpy | - |
| `qutrit-clock-84-test/reducible-limit/coupled_min.py` | numerical search / proposal | CMA-ES minimum of the two-pair limit model. argv: evals, mode (coupled/coarse/fixed), seed offset. | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/gsearch.py` | numerical search / proposal | Global CMA-ES minimisation of w_tau over the nine-ray frame space. | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/ideal.py` | numerical search / proposal | (no docstring) Defines: ray, F0, plane_basis, fixed_lib | numpy | - |
| `qutrit-clock-84-test/reducible-limit/ideal2.py` | numerical search / proposal | (no docstring) Defines: mix, perp2, lib_all, f, run | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/ideal3.py` | numerical search / proposal | (no docstring) Defines: sph, ray, points, mix, perp2, plane_basis | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/inspect_best.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-clock-84-test/reducible-limit/make_coupled_source.py` | packaging / fixture build | Finite split of the coupled-model minimiser, written in search-leader JSON format. | numpy | - |
| `qutrit-clock-84-test/reducible-limit/make_source.py` | packaging / fixture build | Write the record frame in the search-leader JSON format with its LP dual. | numpy | - |
| `qutrit-clock-84-test/reducible-limit/min2211.py` | numerical search / proposal | (no docstring) Defines: lib | numpy, scipy | - |
| `qutrit-clock-84-test/reducible-limit/obl.py` | numerical search / proposal | (no docstring) Defines: build, f, run | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/red.py` | numerical search / proposal | (no docstring) Defines: sph, bloch_rays, rays_from_bloch, f, run | numpy, scipy | - |
| `qutrit-clock-84-test/reducible-limit/split_adv.py` | numerical search / proposal | At the two-coincident-pair frame: minimise the fine 84-clock visibility over the splitting directions of the two pairs, at fixed small scale. | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/split_adv2.py` | numerical search / proposal | Minimise the fine 84-clock visibility over pair splittings and small moves of all rays near a frame with coincident pairs. argv: npy file, eps, evals. | cma, numpy | - |
| `qutrit-clock-84-test/reducible-limit/t1.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-clock-84-test/reducible-limit/verify_coupled.py` | exact check | Standard-library replay of the coupled-minimiser split certificates. Run: python3 -IS verify_coupled.py | none (direct) | - |
| `qutrit-clock-84-test/reducible-limit/verify_pair_tangents.py` | exact check | Replay the two-pair-center and finite-split certificates using exact arithmetic. | none (direct) | - |
| `qutrit-clock-84-test/reducible-limit/verify_record.py` | exact check | Standard-library replay of both record-frame certificates. Run: python3 -IS verify_record.py | none (direct) | - |
| `qutrit-clock-84-test/reducible-limit/wtau.py` | numerical search / proposal | w_tau(F): visibility LP with each clock measurement coarsened over eigenphase clusters closer than chord gap tau. w_tau <= true 84-clock visibility for every tau. | numpy | - |
| `qutrit-clock-84-test/search/adversarial.py` | numerical search / proposal | Floating-point visibility search and dual/primal proposals for certification. | numpy, scipy | - |
| `qutrit-clock-84-test/search/generate_sub_hesse.py` | numerical search / proposal | Build a proposal for the exact rational sub-Hesse separating witness. | numpy | - |
| `qutrit-clock-84-test/search/refine_clusters.py` | numerical search / proposal | Search near duplicated rays, varying center and splitting directions separately. | numpy | - |
| `qutrit-clock-84-test/search/verify_sub_hesse.py` | exact check | Rational separation for all isotropic clock relabelings of one Parseval frame. | none (direct) | qutrit-clock-84-test/verify_clock_84.pyz |
| `qutrit-clock-84-test/tangent/joint.py` | numerical search / proposal | Diagnostic trust-region LP in ray tangents and all Hermitian witnesses. | numpy, scipy | - |
| `qutrit-clock-84-test/tangent/optimize.py` | numerical search / proposal | Diagnostic descent using the active primal/dual of the restricted clock LP. | numpy, scipy | - |
| `qutrit-clock-84-test/tangent/probe.py` | numerical search / proposal | Column-scaled membership LP for frames close to the real locus. | numpy, scipy | - |
| `qutrit-clock-84-test/tangent/transverse.py` | numerical search / proposal | Near-real transverse search on the saved hard jointly real frames. | numpy | - |
| `qutrit-clock-84-test/theory/certify_tube.py` | exact / support module | Rational constants for the phased-SIC moving-clock inclusion in Tube.md. | none (direct) | qutrit-clock-84-test/verify_clock_84.pyz |
| `qutrit-clock-84-test/theory/verify_theory.py` | exact check | Exact rational interval checks for the phased-SIC clock calculation. | none (direct) | qutrit-clock-84-test/verify_clock_84.pyz |

## qutrit-clock-rounding

**Supports:** Direct three-slot clock rounding: primal simulator at 817/1000 for an equal-weight nine-outcome POVM (47 rational basis measurements).

**Source note:** `try/qutrit-clock-rounding/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-clock-rounding/concrete.py` | numerical search / proposal | (no docstring) Defines: frame | numpy | - |
| `qutrit-clock-rounding/covariant_probe.py` | numerical search / proposal | Finite diagnostic of the contrast-polar rule on covariant Hesse costs. | numpy | - |
| `qutrit-clock-rounding/fit_example.py` | numerical search / proposal | One finite LP for a direct nine-output simulator on the stated physical frame. | numpy, scipy | - |
| `qutrit-clock-rounding/stress_clock.py` | numerical search / proposal | A fixed small falsification panel, without trace-band fitting. | numpy | - |
| `qutrit-clock-rounding/test_clock.py` | numerical search / proposal | Diagnostic selection of a basis from the polar factor of three labeled costs. | numpy, scipy | - |
| `qutrit-clock-rounding/verify.py` | exact check | Exact qutrit three-slot and direct nine-output certificates, standard library. | none (direct) | - |

## qutrit-d2-global

**Supports:** Refutation of the squared-determinant partition conjecture on an exact equal-weight nine-ray Parseval frame.

**Source note:** `try/qutrit-d2-global/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-d2-global/build_counterexample.py` | packaging / fixture build | Float proposal for the exact counterexample certificate: exact-frame enclosure via the archived Newton contraction, SDP witness W, and per-triple dual pairs (Y_T, t_T) with Y_T + t_iT I >= W_i. | cvxpy, numpy | - |
| `qutrit-d2-global/common.py` | numerical search / proposal | Shared floating-point helpers: fixed-law visibility under prod D_T^alpha (alpha may be inf). | numpy | - |
| `qutrit-d2-global/cyclic_family.py` | numerical search / proposal | Exactly tight real cyclic family: rays C^k a, C^k a', C^k f (k = 0,1,2), C the coordinate shift, a = (1,p,q), a' = (1,q,p), f = (1,x,x). Tight iff 2 g(a) + g(f) = 0, g(v) = (v0 v1 + v1 v2 + v2 v0)//v/^2. | numpy | - |
| `qutrit-d2-global/floor_d2.py` | numerical search / proposal | After the counterexample: adaptive-weight value at that frame, and how low the squared law goes (float). | cma, numpy | - |
| `qutrit-d2-global/inspect_ce.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-d2-global/iso_bound.py` | numerical search / proposal | Isotropic-witness upper bound on the squared-law visibility (floating point). With W_i = P_i - I/3 the dual gives v <= U(E) = (sum_T m_T S_T - 3)/6, S_T = max over orthonormal bases of sum_i /<u_i, x_i>/^2. S_T is computed by p... | cma, numpy | - |
| `qutrit-d2-global/stage1_full.py` | numerical search / proposal | Stage 1 (floating point): CMA-ES minimum of v under prod D_T^alpha from degenerate, colliding and real starts. argv: evals, alpha. | cma, numpy | - |
| `qutrit-d2-global/stage1_reducible.py` | numerical search / proposal | Stage 1 (floating point): minimise v under prod D_T^alpha on exactly reducible 1+2 frames. argv: evals, alpha. | cma, numpy | - |
| `qutrit-d2-global/stage1_starts.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-d2-global/stage3_structure.py` | numerical search / proposal | Stage 3 diagnostics (floating point): structure of the optimal blocks and witness under prod D_T^2, and a frame-potential comparison. | numpy | - |
| `qutrit-d2-global/t0.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-d2-global/verify_d2_global.py` | exact check | Exact (rational) checks for the squared-determinant partition study. Standard library only. | none (direct) | qutrit-d2-global/verify_d2_global.pyz |

## qutrit-moment-profile

**Supports:** Qutrit moment-profile results: unrestricted bound 177/250, band theorems, narrowed 143/200 trace interval.

**Source note:** `try/qutrit-moment-profile/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-moment-profile/build.py` | packaging / fixture build | Rebuild the standalone verifier from the frozen prior archive and new certificates. | none (direct) | - |
| `qutrit-moment-profile/main.py` | exact / support module | Standalone exact qutrit replay. Requires standard Python with assertions enabled. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/bands/accept_archived.py` | exact / support module | Rationalize and replay an archived-method planted-qubit proposal. | none (direct) | - |
| `qutrit-moment-profile/bands/find_common.py` | numerical search / proposal | Diagnostic bounded-family search. The selected integer parameters allow exact replay. | numpy | - |
| `qutrit-moment-profile/bands/find_tuple.py` | numerical search / proposal | Diagnostic bounded-family search. The selected integer parameters allow exact replay. | numpy | - |
| `qutrit-moment-profile/bands/fit_weights.py` | numerical search / proposal | Numerically propose row planes, then verify each full cell exactly. | numpy, scipy | - |
| `qutrit-moment-profile/bands/fixed_frame_minimax.py` | numerical search / proposal | Fixed-frame SOCP diagnostic for the joint signed STAR, pair and planting scores. | cvxpy, numpy | - |
| `qutrit-moment-profile/bands/search_archived.py` | numerical search / proposal | Run archived proposal routines into the current task's output directory. | none (direct) | - |
| `qutrit-moment-profile/bands/verify_axial.py` | exact check | Exact planted-qubit profiles with an additional axial inequality. | none (direct) | - |
| `qutrit-moment-profile/coupling/repair_high.py` | exact / support module | Generate dense-grid proposals and admit only exactly verified rational profiles. | none (direct) | - |
| `qutrit-moment-profile/majorant/bounded.py` | exact / support module | Three global upper bounds for each conditional volume-polar cost. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/majorant/local_cells.py` | exact / support module | Outward-rounded pointwise envelope on widened node boxes. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/moments/binary_cut.py` | exact / support module | Full binary determinant obstruction and an exact physical two-label witness. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/moments/fixtures.py` | exact / support module | Replay exact projectors, costs and joint branch scores on archived physical tuples. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/moments/near_sic.py` | exact / support module | Uniform small-excess theorem for the all-distinct ternary STAR assignment. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/moments/rows.py` | exact / support module | Exact symmetric-square row constraints and a moment-sensitive polar-pair bound. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/moments/shared_tuple.py` | exact / support module | A physical rational-data family for auditing the unjoined middle trace region. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/moments/tomography.py` | exact / support module | Exact simultaneous binary tests from the pair data of nine independent contacts. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |
| `qutrit-moment-profile/moments/weight_band.py` | exact / support module | Exact all-trace, all-overlap certificate on bands of Parseval contact weights. | none (direct) | qutrit-moment-profile/verify_moment_profile.pyz |

## qutrit-overlap-push

**Supports:** Overlap-push diagnostics (bands, equal-weight, splits, tails) feeding the moment-profile runs.

**Source note:** `try/qutrit-overlap-push/ (sub-notes)`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-overlap-push/bands/normal_faces.py` | exact / support module | Both closed common-normal binary faces on each rational pair trace box. | none (direct) | - |
| `qutrit-overlap-push/bands/propose.py` | numerical search / proposal | Run the archived staggered LP with all writes redirected into this milestone. | none (direct) | - |
| `qutrit-overlap-push/tails/fit725.py` | numerical search / proposal | Use the inherited numerical fitter to propose rational 0.725 continuation tables. | none (direct) | - |
| `qutrit-overlap-push/tails/gate725.py` | exact / support module | (no docstring) Defines: verify | none (direct) | - |

## qutrit-pair-library

**Supports:** Prescribed determinant-weighted partitions with the clock + pair library on one frame.

**Source note:** `try/qutrit-pair-library/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-pair-library/build_adaptive.py` | packaging / fixture build | Price orthogonal columns by sampling scalar compression thresholds, then fit a simulator. | numpy, scipy | - |
| `qutrit-pair-library/build_joined.py` | packaging / fixture build | Generate a proposal for the independent exact replay. | numpy, scipy | - |
| `qutrit-pair-library/build_partitions.py` | packaging / fixture build | Fit a simulator that chooses three bases and assigns every label exactly once. | numpy, scipy | - |
| `qutrit-pair-library/search_libraries.py` | numerical search / proposal | Target each library separately and check the LP dual against its native bases. | numpy | - |
| `qutrit-pair-library/subset_screen.py` | numerical search / proposal | Separate all witnesses W_i=s_i Q with one common rank-one projector Q. | numpy | - |
| `qutrit-pair-library/verify_joined.py` | exact check | Exact certificate for an equal-weight Parseval frame and the full 120-basis library. | none (direct) | qutrit-pair-library/verify_partitions.pyz |

## qutrit-partition-lemma

**Supports:** Fixed determinant partitions for nine qutrit rays: explicit closed form, lift, metric, SIC, weighted, strata; certified thresholds on full-spark frames.

**Source note:** `try/qutrit-partition-lemma/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-partition-lemma/package.py` | packaging / fixture build | Assemble the zero-dependency replay using only the listed source and data files. | none (direct) | - |
| `qutrit-partition-lemma/replay.py` | exact / support module | Entry point for the self-contained exact certificate replay. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/explicit/fit_mixture_obstruction.py` | numerical search / proposal | Generate a rational witness proposal for all triple-dependent polar mixtures. | numpy, scipy | - |
| `qutrit-partition-lemma/explicit/fit_triple_specific.py` | numerical search / proposal | Generate proposals for the interval replay on the archived two-pair frame. | cvxpy, numpy | - |
| `qutrit-partition-lemma/explicit/screen_transport.py` | numerical search / proposal | Floating-point diagnostics for the fixed-marginal transport constructions. | cvxpy, numpy | - |
| `qutrit-partition-lemma/explicit/verify_explicit.py` | exact check | Exact rational transport replay. Standard library only. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/explicit/verify_triple_specific.py` | exact check | Rational replay of a triple-dependent polar-mixture obstruction. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/lift/verify_lift.py` | exact check | Check exact clone normalization and the conditioning identity on a small unequal fixture. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/metric/attack_damped.py` | numerical search / proposal | (no docstring) Defines: score, walk, run | numpy | - |
| `qutrit-partition-lemma/metric/build_metric.py` | packaging / fixture build | Generate rational root, potential, and slot proposals for the metric replay. | mpmath, numpy | - |
| `qutrit-partition-lemma/metric/damped.py` | numerical search / proposal | A finite sequence of analytic matrix-weighted corrections, floating-point diagnostic. | numpy | - |
| `qutrit-partition-lemma/metric/stress_metric.py` | numerical search / proposal | (no docstring) Defines: run | numpy | - |
| `qutrit-partition-lemma/metric/transport.py` | numerical search / proposal | Positivity-aware one-step transport. All printed margins are exploratory. | numpy | - |
| `qutrit-partition-lemma/metric/verify_metric.py` | exact check | Rational residual proof for the eta=1/5, power-one matrix metric. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/reducible/plane.py` | numerical search / proposal | Exact conic formulation on the six-plane-ray plus tripled-axis stratum. | cvxpy, numpy, scipy | - |
| `qutrit-partition-lemma/reducible/stress.py` | numerical search / proposal | Seeded exploratory lower-envelope search of the exact reducible SOCP. | numpy | - |
| `qutrit-partition-lemma/reducible/verify_plane.py` | exact check | (no docstring) Defines: verify | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/search/build_exact_weyl.py` | packaging / fixture build | Generate exact-field certificate data from approximate conic solutions. | numpy | - |
| `qutrit-partition-lemma/search/exact_weyl.py` | exact / support module | Verify the rational Weyl orbit's full primal and matrix witness certificates. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/search/partition_sdp.py` | numerical search / proposal | Full qutrit matrix-marginal SDPs using Clarabel's real PSD cones. | clarabel, numpy, scipy | - |
| `qutrit-partition-lemma/search/stress.py` | numerical search / proposal | Replay the fixed-law frame stress test and multi-direction local descent. | numpy, scipy | - |
| `qutrit-partition-lemma/sic/build_rational.py` | packaging / fixture build | Generate numerical proposals only. verify_rational.py checks the actual bounds. | numpy | - |
| `qutrit-partition-lemma/sic/scout.py` | numerical search / proposal | (no docstring) Defines: rays, score | numpy | - |
| `qutrit-partition-lemma/sic/verify_rational.py` | exact check | Rational two-sided bounds for all four partition rules on one Gaussian-rational frame. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/sic/verify_sic.py` | exact check | Algebraic scalar witness and second-order variation at Hesse. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |
| `qutrit-partition-lemma/strata/five_in_plane.py` | numerical search / proposal | Adversarial search along a stratum with exact zeros in the partition marginals. | numpy | - |
| `qutrit-partition-lemma/weighted/collect_archive.py` | exact / support module | Snapshot the compact archived inputs used by the standalone weighted replay. | none (direct) | - |
| `qutrit-partition-lemma/weighted/propose_shared.py` | numerical search / proposal | Use a float polar proposal to select trial bases for the central shared tuple. | numpy | - |
| `qutrit-partition-lemma/weighted/rationalize_finalists.py` | numerical search / proposal | Freeze recoverable numerical trial finalists as Gaussian-rational ray/cost tuples. | numpy | - |
| `qutrit-partition-lemma/weighted/replay_trials.py` | numerical search / proposal | Recover score-only trial inputs using the archived runner and its original launch flags. | numpy | - |
| `qutrit-partition-lemma/weighted/verify_weighted.py` | exact check | Standalone exact replay for the weighted obstruction and determinant-swap bound. | none (direct) | qutrit-partition-lemma/verify_partition_lemma.pyz |

## qutrit-partition-proof

**Supports:** Fixed determinant partitions at 3/4: diagnostic and exact spectrum (theorem not proved).

**Source note:** `try/qutrit-partition-proof/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-partition-proof/d2_floor.py` | numerical search / proposal | Phase 1 item 4 (floating point): CMA-ES minimum of the fixed-law visibility under prod D_T^alpha. argv: evals, alpha. | cma, numpy | - |
| `qutrit-partition-proof/hesse_hessian.py` | numerical search / proposal | Second-order form of the fixed-law visibility at Hesse on the 20 physical tangent directions. Floating point. argv: alpha, eps. | numpy | - |
| `qutrit-partition-proof/hesse_local.py` | numerical search / proposal | Is Hesse a strict local minimum of the fixed-law visibility under prod D_T^alpha? Floating point. Scans random tangent directions and the phased SIC family. | numpy | - |
| `qutrit-partition-proof/phase1.py` | numerical search / proposal | Phase 1 diagnostic (floating point): one affine-scaling step from Q = (1-eta) base + eta I/3 under partition weights prod D_T^alpha. rho <= 1 means the single step is positive. | numpy | - |
| `qutrit-partition-proof/phase1_inspect.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-partition-proof/phase2.py` | numerical search / proposal | Phase 2 numbers (floating point): how far the operator-norm route is from rho <= 1. | numpy | - |
| `qutrit-partition-proof/verify_partition_proof.py` | exact check | Exact (rational) checks behind the obstruction verdict. Standard library only. | none (direct) | qutrit-partition-proof/verify_partition_proof.pyz |

## qutrit-ramsey-harmonic

**Supports:** Clock + pair floor, Ramsey squeeze, CP^2 harmonic bound: three negative levers with exact checks.

**Source note:** `try/qutrit-ramsey-harmonic/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-ramsey-harmonic/build_verifier.py` | packaging / fixture build | Build verify_ramsey_harmonic.pyz: standard-library replay of every exact check in this folder. | none (direct) | - |
| `qutrit-ramsey-harmonic/harmonic/coherent.py` | numerical search / proposal | Float numerics (Metropolis MCMC). Coherent weights w_m(U) = prod_i /<u_i,b_i>/^{2m} (flag degree 3m, a sum-of-squares polynomial density) centred on a best basis b; value of the hard-max score. Usage: coherent.py hesse/m63 | numpy, scipy | - |
| `qutrit-ramsey-harmonic/harmonic/common.py` | numerical search / proposal | Shared float helpers: fixtures, CP^2 quadrature, harmonic truncation on Sym^D. | numpy | - |
| `qutrit-ramsey-harmonic/harmonic/degree_caps.py` | numerical search / proposal | Float numerics. Upper cap for 'Haar reweighted by a degree<=D polynomial density' on a tuple: E_mu[sum_i phi(u_i)] = E_mu[sum_i phi_{<=D}(u_i)] <= max_U sum_i phi_{<=D}(u_i). Usage: degree_caps.py hesse/m63 [Dmax] [na nth] | numpy, scipy | - |
| `qutrit-ramsey-harmonic/harmonic/haar_search.py` | numerical search / proposal | Float numerics. Haar hard-max threshold v_Haar(tuple) = sup{v : int phi_v >= 0}: values on fixtures and a crude adversarial search over small tight frames with arbitrary complementary PSD costs. Usage: haar_search.py | numpy, scipy | - |
| `qutrit-ramsey-harmonic/harmonic/sos_lower.py` | numerical search / proposal | Float numerics (Monte Carlo). Achievable values for sum-of-squares polynomial densities on bases: w(U) = /<Psi, u1^{m1} (x) u2^{m2} (x) u3^{m3}>/^2 (flag degree m1+m2+m3), hard-max labels. Train eigenvector on one Haar sample, ... | numpy | - |
| `qutrit-ramsey-harmonic/harmonic/verify_harmonic.py` | exact check | Exact checks for Harmonic-orthogonality.md. Standard library only: python3 -IS verify_harmonic.py | none (direct) | qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz |
| `qutrit-ramsey-harmonic/libraries/adversary.py` | numerical search / proposal | Adversarial minimisation of v_Bloch over contact tuples (float numerics only). | cma, numpy | - |
| `qutrit-ramsey-harmonic/libraries/bloch_psi.py` | numerical search / proposal | Planted-ray + antipodal Bloch-sphere bound. | numpy, scipy | - |
| `qutrit-ramsey-harmonic/libraries/coarse.py` | numerical search / proposal | Visibility LP for libraries of projective measurements with elements of any rank, and the mixing-oblivious (coarse) library at reducible frames. | numpy, scipy | - |
| `qutrit-ramsey-harmonic/libraries/core.py` | numerical search / proposal | (no docstring) Defines: hvec, clock_basis, vis, projs, full_vis | numpy, scipy | - |
| `qutrit-ramsey-harmonic/libraries/coupled.py` | numerical search / proposal | Coupled first-order limit model at a two-pair collision (Pair-tangents.md): one splitting direction per pair fixes all its clocks through M_q(d). | numpy | - |
| `qutrit-ramsey-harmonic/libraries/generate_120.py` | numerical search / proposal | Float proposal for verify_120: 120-basis LP dual, clock rows via the archived generator, pair vectors. argv: source rays (.npy 9x3 complex, or search JSON), output .json.gz, visibility fraction, expected ceiling. | numpy | - |
| `qutrit-ramsey-harmonic/libraries/hesse_mixed.py` | numerical search / proposal | Float scan: Hesse rays (fixed), arbitrary complementary costs / traces. Random sampling + CMA-ES minimisation. | cma, numpy | - |
| `qutrit-ramsey-harmonic/libraries/inspect_adv.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-ramsey-harmonic/libraries/lib120.py` | numerical search / proposal | v_84 (clock), v_36 (pair bases eig(P_i-P_j)), v_120 (both) for nine-ray equal-weight frames, and CMA-ES global minimisation. argv: evals, objective (120/36/84), seed offset. | cma, numpy | - |
| `qutrit-ramsey-harmonic/libraries/lib120_check.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-ramsey-harmonic/libraries/lib120_starts.py` | numerical search / proposal | (no docstring) Top-level script. | numpy | - |
| `qutrit-ramsey-harmonic/libraries/verify_120.py` | exact check | Exact upper bound on the visibility of the 120-basis library (84 isotropic clock bases plus the 36 pair bases eig(P_i - P_j)) on one exact equal-weight Parseval frame, over every relabelling. | none (direct) | qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz |
| `qutrit-ramsey-harmonic/libraries/verify_bloch.py` | exact check | Exact / outward-rounded checks for the planted-ray + antipodal Bloch bound. Run: python3 -IS verify_bloch.py (standard library only, assertions on) | none (direct) | qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz |
| `qutrit-ramsey-harmonic/libraries/wtau.py` | numerical search / proposal | w_tau(F): visibility LP with each clock measurement coarsened over eigenphase clusters closer than chord gap tau. w_tau <= true 84-clock visibility for every tau. | numpy | - |
| `qutrit-ramsey-harmonic/ramsey/framelib.py` | numerical search / proposal | Shared float helpers: tight frames of 9 rays in C^3, blue graph, polar triple scores. | numpy | - |
| `qutrit-ramsey-harmonic/ramsey/frames_opt.py` | numerical search / proposal | Float optimisation over equal-weight tight frames (9 rays in C^3). mode minF : minimise F = max_triple min_i d_i^2 (how robustly can the triple test fail?) mode far : maximise an 'anti-SIC' functional subject to F <= 11/12 - ma... | numpy, scipy | - |
| `qutrit-ramsey-harmonic/ramsey/frames_structure.py` | numerical search / proposal | Float: structure of selected triple-test-failing (T-free) frames; larger random sample. | numpy | - |
| `qutrit-ramsey-harmonic/ramsey/frames_survey.py` | numerical search / proposal | Float survey: archived frames, explicit K_{4,5} frame, random tight frames. | numpy | - |
| `qutrit-ramsey-harmonic/ramsey/task1_numeric.py` | numerical search / proposal | Float exploration for task 1: polar single-triple region at v=3/4. d_i = (sqrt G)_ii ; pass iff min_i d_i^2 >= 11/12. | numpy, scipy | - |
| `qutrit-ramsey-harmonic/ramsey/verify_ramsey.py` | exact check | Exact checks for Ramsey-clique.md. Standard library only: python3 -IS verify_ramsey.py All arithmetic is in Fractions / integers; square roots are enclosed by outward-rounded rational bounds from integer isqrt. | none (direct) | qutrit-ramsey-harmonic/verify_ramsey_harmonic.pyz |

## qutrit-star-joint-0715

**Supports:** Qutrit joint signed-STAR profile at 143/200; trace-only tables; virtual-measure obstruction.

**Source note:** `try/qutrit-star-joint-0715/Result.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `qutrit-star-joint-0715/build.py` | packaging / fixture build | Build the standalone exact verifier with a byte-for-byte frozen prior archive. | none (direct) | - |
| `qutrit-star-joint-0715/main.py` | exact / support module | Replay the frozen qutrit proofs and check exactly which trace bands they cover. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/bands/band_checker.py` | exact / support module | Exact signed-STAR band certificates with optional distinguished slots. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/bands/check_switched.py` | exact check | Rationalize an inherited switched-planted proposal and replay it locally. | none (direct) | - |
| `qutrit-star-joint-0715/bands/continuation.py` | exact / support module | Continue an inherited table onto a nearby rational trace interval. | none (direct) | - |
| `qutrit-star-joint-0715/bands/gate.py` | exact / support module | Check the pair and planted lower bounds used by the band solver. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/bands/normal_sampling.py` | exact / support module | Add the proven common-normal faces to numerical proposal generation. | none (direct) | - |
| `qutrit-star-joint-0715/bands/refit.py` | exact / support module | Fit with the inherited staggered mesh, then perform rational acceptance. | none (direct) | - |
| `qutrit-star-joint-0715/bands/refit_switched.py` | exact / support module | Warm-start the exact-checkable switched-planted proposal family. | none (direct) | - |
| `qutrit-star-joint-0715/bands/rejected.py` | exact / support module | Replay two exact obstructions to unretuned endpoint continuations. | none (direct) | - |
| `qutrit-star-joint-0715/bands/replay.py` | exact / support module | Replay only exact certificates embedded in the enclosing archive. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/bands/slot_lp.py` | numerical search / proposal | Fit distinguished slot offsets on a continued signed-STAR profile. | scipy | - |
| `qutrit-star-joint-0715/bands/tiling.py` | exact / support module | Run a bounded staggered-mesh diagnostic across the original open trace band. | none (direct) | - |
| `qutrit-star-joint-0715/geometry/geometry_rows.py` | exact / support module | Every-cost signed STAR test from weighted projector Gram data on a fixed geometry. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/geometry/outlier/fit.py` | numerical search / proposal | Numerical plane proposals. Only verify_cell admits a certificate. | numpy, scipy | - |
| `qutrit-star-joint-0715/geometry/outlier/merge.py` | exact / support module | Generate a compact cover. Accepted cells always pass the exact checker. | none (direct) | - |
| `qutrit-star-joint-0715/geometry/outlier/outlier.py` | exact / support module | Signed STAR with one distinguished weight and eight ordinary contact weights. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/geometry/outlier/refinement.py` | numerical search / proposal | Certify the signed STAR row bound after refinement to ten labeled slots. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/joint/draw_filter.py` | exact / support module | Exact diagnostic for clipping and switching a fixed-default pair draw. | none (direct) | - |
| `qutrit-star-joint-0715/joint/inherited.py` | exact / support module | Access the immutable moment-profile replay and its nested coefficient archive. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/joint/joint_kernel.py` | exact / support module | Exact signed-STAR, paired-plane and planted common-data kernel. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/joint/lower/edge_credit.py` | exact / support module | Retest the archived lower profile after a localized high-trace charge adjustment. | none (direct) | - |
| `qutrit-star-joint-0715/joint/lower/fit.py` | numerical search / proposal | Generate and independently replay a narrowly targeted lower continuation. | none (direct) | - |
| `qutrit-star-joint-0715/obstruction/cluster.py` | exact / support module | Exact high-trace overlap concentration forced by physical binary failure. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/obstruction/edge_fit.py` | numerical search / proposal | Search for finite two-type obstructions to relaxations that average compatible edges. | numpy, scipy | - |
| `qutrit-star-joint-0715/obstruction/extended_grid.py` | exact / support module | Diagnostic LP retaining x=1 and the certified high-group concentration cut. | none (direct) | - |
| `qutrit-star-joint-0715/obstruction/fivefold.py` | exact / support module | Exact quadratic certificate for every fivefold split of the cost traces. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/obstruction/fixed_mixture_scout.py` | numerical search / proposal | Fixed-frame SOCP diagnostic for the joint signed STAR, pair and planting scores. | cvxpy, numpy | - |
| `qutrit-star-joint-0715/obstruction/one_pivot.py` | exact / support module | Exact endpoint check for one label carrying most of the trace excess. | none (direct) | - |
| `qutrit-star-joint-0715/obstruction/refine_max.py` | numerical search / proposal | (no docstring) Top-level script. | scipy | - |
| `qutrit-star-joint-0715/obstruction/spectral_plant.py` | exact / support module | Rational scalar check for an eigenvector-planted qutrit simulator. | none (direct) | - |
| `qutrit-star-joint-0715/obstruction/trace_hinge_fit.py` | numerical search / proposal | Proposal LP combining collision mass and conditional-pair trace-hinge bounds. | numpy, scipy | - |
| `qutrit-star-joint-0715/obstruction/two_type_scout.py` | numerical search / proposal | Search a symmetric two-type Gram relaxation, using the same signed strategy scores. | numpy, scipy | - |
| `qutrit-star-joint-0715/obstruction/verify_dual.py` | exact check | Exact optimality of the seven-atom virtual measure on its specified finite LP. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |
| `qutrit-star-joint-0715/obstruction/verify_virtual.py` | exact check | Exact two-type finite edge measure and a five-contact consistency cut. | none (direct) | qutrit-star-joint-0715/verify_star_joint_0715.pyz |

## reducible

**Supports:** Global exclusion of reducible Hesse competitors: 793253/1000000 (d=3, common reducing line) and 782441/1000000 (d=4, blocks 1,1,2).

**Source note:** `try/reducible/Reducible.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `reducible/double_solve.py` | numerical search / proposal | Generate SOCP proposals on the finite two-meridian net. | clarabel, numpy, scipy | - |
| `reducible/grid_solve.py` | numerical search / proposal | Generate SOCP proposals on the finite two-meridian net. | clarabel, numpy, scipy | - |
| `reducible/package.py` | packaging / fixture build | Bundle the proof checker and its integer proposals for isolated replay. | none (direct) | - |
| `reducible/pair_scout.py` | numerical search / proposal | Diagnostic for a fixed-angle subfamily: all pair orientations, shifts and radii. | numpy, scipy | - |
| `reducible/planar_solve.py` | numerical search / proposal | Generate proposals for the planar vertices of the double-flag net. | clarabel, numpy, scipy | - |
| `reducible/repair_double.py` | numerical search / proposal | Three difficult nodes use edge-dependent flag leakage. | clarabel, numpy, scipy | - |
| `reducible/verify.py` | exact check | Exact replay. Place beside edges.gz or run the self-contained zip application. | none (direct) | reducible/verify_reducible.pyz |

## structural

**Supports:** Anisotropic contacts, nonlinear polar repair and the level-two test.

**Source note:** `try/structural/Three-avenues.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `structural/anis_search.py` | numerical search / proposal | Adversarial numerical contact-cost search, with all qutrit label multisets. | numpy | - |
| `structural/level2.py` | numerical search / proposal | Numerical H2 diagnostic for Eq. (18)-(21), Brinster et al. | cvxpy, numpy, scipy | - |
| `structural/level2_dual.py` | exact / support module | Dual proposal for the lowest diagnostic; its rational inequalities are replayed separately. | none (direct) | - |
| `structural/level2_feasible.py` | exact / support module | Produce strictly feasible proposals at the tested visibility; replay uses integers. | none (direct) | - |
| `structural/primal_search.py` | numerical search / proposal | Propose volume-polar responses with an independently optimized binary repair. | cvxpy, numpy | - |
| `structural/replay_h2.py` | exact / support module | Integer and rational level-two feasibility replay. | none (direct) | auxiliary-helstrom/verify_auxiliary.pyz; compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz (+5 more) |
| `structural/verify_structural.py` | exact check | Exact checks for the three structural avenues. No third-party modules. | none (direct) | compressed-dual/verify_compressed.pyz; flag-sos-engine-v2/verify_recovery_v2.pyz; planted-hybrid/verify_planted.pyz (+2 more) |

## tilted-planted

**Supports:** Exact finite floor of one-plane tilting over the archived POVMs and contact tuples.

**Source note:** `try/tilted-planted/Tilted-planted.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `tilted-planted/build.py` | packaging / fixture build | (no docstring) Top-level script. | none (direct) | - |
| `tilted-planted/check_tilt.py` | exact check | Standalone replay helpers. Integer matrices use real/imaginary pairs. | none (direct) | tilted-planted/verify_tilt.pyz |
| `tilted-planted/contacts.py` | exact / support module | Rigorous fixed-contact polar certificate, including whitening of all inputs. | none (direct) | tilted-planted/verify_tilt.pyz |
| `tilted-planted/dispersion.py` | numerical search / proposal | Find rational separating multipliers for a one-dimensional trace cover. | numpy, scipy | - |
| `tilted-planted/explore.py` | numerical search / proposal | (no docstring) Defines: pack, evaluate, run | numpy | - |
| `tilted-planted/frames.py` | numerical search / proposal | Produce primal labeled mixtures by column generation on pivot-row profiles. | numpy, scipy | - |
| `tilted-planted/identities.py` | exact / support module | Coefficient checks by interpolation for the operator and tangent reductions. | none (direct) | tilted-planted/verify_tilt.pyz |
| `tilted-planted/main.py` | exact / support module | (no docstring) Defines: main | none (direct) | tilted-planted/verify_tilt.pyz |
| `tilted-planted/primal.py` | numerical search / proposal | Primal feasibility proposals for normalized frames underlying fresh contact walks. | highspy, scipy | - |
| `tilted-planted/roof.py` | numerical search / proposal | Numerical QCQP dual proposal using row/column unitarity and pivot profiles. | cvxpy, scipy | - |
| `tilted-planted/two_planes.py` | numerical search / proposal | Find twirlable tilted bases on the two-tetrahedron frame. | scipy | - |
| `tilted-planted/universal.py` | exact / support module | Rational/interval scalar closure of the variance and trace-dispersion tests. | none (direct) | tilted-planted/verify_tilt.pyz |

## variational

**Supports:** Variational reduction: local extremality of qutrit Hesse and of the flagged tetrahedron, normal cones.

**Source note:** `try/variational/Variational.md`

| script | role | description | third-party (direct imports) | bundled in |
|---|---|---|---|---|
| `variational/alternate.py` | exact / support module | Helstrom fractional support step paired with the exact projective-hull formulation. | none (direct) | - |
| `variational/axial.py` | exact / support module | Primal proposals on the axial sharp-flag stratum. Only the certificate is used for bounds. | none (direct) | - |
| `variational/axial_check.py` | exact / support module | (no docstring) Defines: verify_axial | none (direct) | variational/verify_variational.pyz |
| `variational/build.py` | packaging / fixture build | (no docstring) Top-level script. | none (direct) | - |
| `variational/endpoint_check.py` | exact / support module | Exact checks at finite diagnostic endpoints; these do not test stationarity. | none (direct) | variational/verify_variational.pyz |
| `variational/equalize.py` | exact / support module | Produce an explicit simulation after the three-row trace equalization. | none (direct) | - |
| `variational/flag_scout.py` | numerical search / proposal | Search the entire four-qubit-ray sharp-flag stratum using the full hull SDP. | none (direct) | - |
| `variational/invariants.py` | exact / support module | Exact trace/overlap spectra from a Gaussian-integer Parseval projector. | none (direct) | variational/verify_variational.pyz |
| `variational/landscape.py` | numerical search / proposal | Numerical Stiefel descent for the full qutrit projective-hull SDP. | cvxpy, numpy | - |
| `variational/local.py` | exact / support module | Exact endpoint and Jacobian checks. Python 3 standard library only. | none (direct) | variational/verify_variational.pyz |
| `variational/proposals.py` | exact / support module | Primal feasible-block and dual-majorant proposals at diagnostic endpoints. | none (direct) | - |
| `variational/tetra_local.py` | exact / support module | (no docstring) Defines: ip, sum_complex, comm, hs, gram_cols, pd | none (direct) | variational/verify_variational.pyz |
| `variational/verify.py` | exact check | Standalone certificate for the variational reduction and local theorems. | none (direct) | variational/verify_variational.pyz |

## Data not copied

No data, log or note files of the archive are copied into `paper/code/` (1869 files, 222 MB in total: 902 .json, 455 .log, 267 .gz, 93 .npz, 54 .npy, 46 .txt, 46 .jsonl, 4 .csv). The data that the verifiers need is either inside the `.pyz` archives or copied next to the loose verifiers in `../verifiers/`.

Data files over 5 MB (all skipped; none is needed by a verifier outside its `.pyz`):

- `try/reducible/double_edges.gz` (33.5 MB)
- `try/joint-certificates/ququart/cs_edges.gz` (33.0 MB)
- `try/gibbs-weingarten/evaluator/results/screen.csv` (16.7 MB)
- `try/ququart-refutation-hunt/cert/rotation-simulators.json.gz` (10.2 MB)
- `try/reducible/edges.gz` (7.8 MB)
- `try/qutrit-075-direct/blocks/qutrit_edges.gz` (7.8 MB)
- `try/low-outcome/nodes4.json.gz` (6.4 MB)
- `try/tilted-planted/fresh_primal.gz` (5.9 MB)
- `try/joint-certificates/ququart/cs_repair.gz` (5.8 MB)
- `try/gibbs-weingarten/evaluator/results/fixtures.txt` (5.6 MB)
- `try/gibbs-weingarten/evaluator/results/final.csv` (5.3 MB)
