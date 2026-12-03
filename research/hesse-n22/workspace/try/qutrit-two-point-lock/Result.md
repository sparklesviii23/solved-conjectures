# Per-ray two-point reduction of the lock

**Nothing here is a proof.** All numbers are floating point; LP values are grid LPs and so are lower estimates of the true optimum. No `python3 -IS` certificate in this folder yet. Gate 2 was run at trace level only (isotropic costs). Nothing outside this folder was modified.

Where things ran: Gate 1 runs marked "workspace" ran in the terminal of a new workspace on app.quadrillion.ai, on its built-in 8-core CPU. Gate 2 runs marked "GPU machine" ran on one on-demand RTX PRO 6000 (32 CPU, 5.54 credits/hr) attached to that workspace after the go-ahead. The GPU itself does almost nothing: the work is a CPU linear program, and CUDA's batched eigensolver rejected the 300,000-triple batch, so the eigen step runs on CPU there too. Everything else ran locally.

## Gate 0: the reduction (`gate0.py`, `gate0.log`)

For a Parseval frame and a ray `j`, put `φ_a = K_j ψ_a` with the phase of `ψ_a` fixed by `<ψ_j|ψ_a> ≥ 0`.

| Check | Worst deviation |
|---|---:|
| (i) `Σ c_a φ_a φ_a^* = K_j` | 7.0e-15 |
| (ii) `D_jab = det Gram(φ_a, φ_b)` | 8.9e-16 |
| (iii) polar leak operator of `(j, a, b)` is a function of the phase-fixed pair `(φ_a, φ_b)` | 1.2e-15 |
| (iv) `N_j / c_j` as a pair sum equals the triple sum | 2.7e-16 |
| (v) two-branch flag simulation reproduces the depolarised POVM at `v = f(w)` | 7.3e-17 |
| `f(√(2/3)) = (8+3√6)/20`, `f(√3/2) = (11+6√3)/26`, `f(w) = 1 − 3(1−w)/(2(2−w))` | exact, both true |

Frames: Hesse, flagged tetrahedron, flagged trine, random `n = 4, 5, 7, 9`.

- Correction to the earlier claim: without the phase gauge, (iii) is false (deviation up to 0.68). The conditional measure lives on the full ball of `C²`.
- Consequence: for a `Y`-oblivious law, ray `j`'s lock is a quadratic form in a measure `ν` on that ball with `∫ φφ^* dν = I_2`, `∫ |φ|² dν = 2` and total mass at most 3.

## Gate 1: calibration on plain volume-polar, isotropic costs (`gate1.py`)

Target: the archive's sharp value `(1+√3)/4 = 0.683013` (`try/Dual-weighted-polar.md`), i.e. `κ* = (3−√3)/12 = 0.105662`.

Certificate: `(1−p)·infid ≤ (g(t)+g(t′))(p − ½) + κ − …` pointwise in `(t, t′, p, θ)`, with `t = |φ|²`, `p = |<φ,φ′>|²/(tt′)`, `θ = arg<φ,φ′>`. Then `v = 1 − 3κ`.

| Information used | Grid | `κ` | `v = 1 − 3κ` | `κ/κ*` | Where |
|---|---|---:|---:|---:|---|
| first moment only | 61 × 61 × 72 | 0.329428 | 0.011715 | 3.118 | workspace |
| + total mass `≤ 3` | 61 × 61 × 72 | 0.121363 | 0.635911 | 1.149 | workspace |
| + Legendre positive-definite kernels in the Bloch angle, degree ≤ 4 | 31 × 41 × 36 | 0.111673 | 0.664981 | 1.057 | local |
| same, degree ≤ 10 | 31 × 41 × 36 | 0.111622 | 0.665134 | 1.056 | local |
| + phase kept, disk-polynomial kernels of order ≤ 3 | 21 × 25 × 16 | 0.105314 | 0.684059 | 0.997 | local |
| same, order ≤ 6 | 21 × 25 × 16 | 0.105314 | 0.684059 | 0.997 | local |
| order ≤ 3, medium grid (188,500 constraints) | 25 × 29 × 20 | 0.105428 | 0.683715 | 0.998 | local |
| order ≤ 3, fine grid (392,832 constraints) | 31 × 33 × 24 | 0.105552 | 0.683345 | 0.9990 | workspace |

- **Verdict so far: the calibration passes once the phase is kept.** The two-point LP with first moment, mass bound, and positive-definite kernels on the ball reproduces the sharp constant to 0.3%. It lands slightly on the optimistic side, as a coarse grid LP must.
- First moment alone is useless (0.012). The mass bound does most of the work. The Bloch-angle kernels close two thirds of the rest; the phase kernels close the remainder.
- Unlike the killed three-point attempt, positive-definite terms **do** help here.
- The value converges to the landmark from the optimistic side as the grid refines: 0.684059, 0.683715, 0.683345 against 0.683013.
- Hesse consistency: every row satisfies `κ ≥ (1−t_3)/3 = 0.068957`.

## Gate 2a: local law plus certificate, trace level (`gate2.py`)

Question at this level: with isotropic costs, is there a triple-local law (probabilities over the polar basis and 72 bases through a ray of the triple) whose mean leak per ray is certified below `2τ` by the Gate 1 certificate class? This is necessary for the operator lock, not sufficient.

The law is a free probability vector per sampled triple, the same vector in all three roles of the triple; law and certificate are solved in one LP. Each round adds fresh triples on which the current certificate cannot be met.

| Run | Pool | `κ` | `v_iso = 1 − 3κ` | Fresh triples violating | Where |
|---|---:|---:|---:|---|---|
| polar only (calibration), round 5 | 17,257 | 0.105580 | 0.683259 | 764 of 300,000 (0.25%) | GPU machine |
| full law, round 0 | 3,081 | 0.092756 | 0.721732 | 321 of 20,000 (1.60%) | local smoke test |
| full law, round 2 | 3,540 | 0.093155 | 0.720535 | 67 of 20,000 (0.34%) | local smoke test |
| full law, round 0 | 6,081 | 0.092957 | 0.721128 | 1,125 of 100,000 (1.12%) | local |
| full law, round 4 | 8,046 | 0.093313 | 0.720062 | 123 of 100,000 (0.12%) | local |
| full law, round 0 | 12,081 | 0.093069 | 0.720794 | 1,410 of 300,000 (0.47%) | GPU machine |
| full law, round 1 | 13,491 | 0.093327 | 0.720020 | 415 of 300,000 (0.14%) | GPU machine |

- Calibration holds in this formulation too: polar only gives 0.68326 against the landmark 0.683013.
- **Verdict: no.** The best triple-local law certifies `v_iso ≈ 0.7200` for isotropic costs, below 3/4. The value has converged: 0.72013, 0.72010, 0.72008, 0.72006 over the last local rounds, and 0.72002 on the larger pool of the GPU machine. Two machines, two pool sizes, same number.
- The law helps (0.683 with polar only, 0.720 with anchored bases, about 40% of the mass on them) but closes only about half the distance to 3/4.
- What this rules out: a proof of even the isotropic-cost lock at 3/4 from a triple-local law certified by first moment, mass bound and zonal positive-definite kernels. Since the trace lock is necessary for the operator lock, Gate 2b (anisotropic costs) cannot pass with this class either and was not run.
- What it does **not** show: that no local law exists. The certificate class is tight for plain volume-polar (Gate 1), but nothing says it is tight once the law varies. No lower bound (a frame family on which every local law fails) was computed.
- Reference points: Core-4 with frame-dependent weights passes everything tested at 0.767 for arbitrary costs; the archive certifies 0.757 for isotropic costs with weighted polar. So the missing 0.03 to 0.05 is information about the frame beyond its first moment and total mass. The natural candidate is the second moment `Σ c_i c_j x_ij²` (the 2-design defect), which is not available to a two-point first-moment certificate.
- The GPU-machine run was stopped after round 1 of 5 (each round takes about 25 minutes of CPU linear programming and the value had converged); the machine was then removed. Its logs and JSON files remain in the workspace folder.

## Not done

- Gate 2b (operator version); a lower bound showing whether the 0.72 is the method's limit or the law's.
- A certificate that also uses the second moment of the frame.
- Operator (anisotropic-cost) version of Gate 1.
- Any exact certificate.

## Files

- `gate0.py`, `gate0.log`
- `gate1.py`, `gate1.json`, `gate1_local_mid.log`, `.json`; in the workspace: `gate1_mass0.log`, `gate1_mass1.log`, `gate1_full.log`
- `gate2.py`, `g2_polar_smoke.json`, `g2_smoke.json`; on the GPU machine: `gate2_polar.log`, `.json`, `gate2_law.log`; local cross-check `gate2_law_local.log`, `.json`
