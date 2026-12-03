# k = 6 bridge: one half proved at 2.753, the other half fails there

**Statement 1 + Statement 2 do not close unrestricted `v_3 ≥ 3/4`.** Statement 1 is proved, conditionally on a cited theorem, with constant 2.753. Statement 2 is false at 2.753 and appears true at 2.2. The numerical worst case of Statement 1 is about 2.11 to 2.35, so the bridge survives numerically, with a gap between what is proved and what is needed.

Status labels: **exact** (rational arithmetic, `verify_k6_bridge.pyz`), **cited** (theorem from the literature, statement checked against the paper), **float** (floating-point optimiser output).

## Track A: Statement 1

Notation: `A_i = c_i P_i`, `Σ A_i = I`, `S_T = Σ_{i∈T} A_i` for a triple `T`; the other six rays carry `I − S_T`.

### Numbers (float)

| Quantity | Worst value found over nine-ray tight frames | How |
|---|---:|---|
| `min_T λ_max(S_T)` | 0.5925 | 8 CMA-ES runs of 30,000 evaluations (0.5851 to 0.5925) |
| `min_T κ(I − S_T)`, inherited weights | 2.3485 | same (2.2502 to 2.3485) |
| `min_Q κ*(Q)`, reweighted | 2.1142 | `../qutrit-kappa-bridge/k6/` |

- `min_T λ_max(S_T) ≤ 3/5` held in every run. It is a conjecture, not a theorem.
- Reweighting matters: on the worst inherited-weight frame (2.3485) the reweighted value is 1.5729.
- On the saved 2.1142 maximiser: `min_T λ_max = 0.5526`, inherited κ 2.2259, weights between 0.298 and 0.356. The hard frames have nearly equal weights, so the low-weight shortcut (`c_0 + c_1 + c_2 ≤ τ`) does not help: with equal weights that sum is 1.
- Hesse: `min_T λ_max = 1/2`, inherited and reweighted κ both 2.

### Theorem (exact + cited)

For every family of nine rank-one positive matrices on `C³` summing to `I`:

1. **(exact)** `(1/84) Σ_T det(xI − S_T) = x³ − x² + x/4 − 1/84`. The expected characteristic polynomial does not depend on the frame, because `Σ_T e_j(S_T) = C(9−j, 3−j)·C(3, j)` by Cauchy–Binet. Checked on Hesse and on a rational unequal-weight frame, and against Lemma 5.3 of Marcus–Spielman–Srivastava, *Interlacing Families III* (Israel J. Math. 2021, arXiv:1712.07766) at `(m, d, k) = (9, 3, 3)`.
2. **(exact)** `84x³ − 84x² + 21x − 1` has exactly one root above 1/2, its largest root `τ*`, and `0.63673 < τ* < 0.63674`.
3. **(cited)** By Theorem 5.4 of that paper the polynomials `det(xI − S_T)` over 3-subsets form an interlacing family, and by Theorem 2.7 some leaf has largest root at most that of the expected polynomial. So some triple has `λ_max(S_T) ≤ τ*`.
4. **(exact arithmetic)** Then `(1 − τ*) I ⪯ I − S_T ⪯ I`, so the six remaining rays with inherited weights have condition number at most `1/(1 − τ*) < 2.753`.

Hence `min_{|Q|=6} κ*(Q) ≤ 2.753` for every nine-ray tight frame.

**Caveat on step 3.** The paper states its results for real vectors `u_i ∈ R^n` with `Σ u_i u_i^T = I`. Our rays are complex. I read the statements (Theorem 5.4, Theorem 2.7, Lemma 5.3) and believe the argument is field-independent, but I did not check the proof line by line. For jointly real frames the theorem applies as stated.

`τ*` is above 3/5, so this route proves 2.753 and not 2.5. The averaged-polynomial bound cannot do better with uniform sampling: the polynomial is the same for every frame.

Not attempted: non-uniform sampling of triples, the barrier-function argument (A2), and closed-form reweighting (A3).

~~~sh
python3 -IS verify_k6_bridge.pyz
~~~

## Track B: Statement 2

### Kill-test (float)

Minimum six-label lock value over six-ray sets with `κ*(Q) ≤ cap`, seeded from earlier minimisers, a Hesse six-subset, flagged tetrahedron plus two rays, rank 2 + 1, and random (`killtest.py`, 8 seeds, three restarts each):

| Cap | Lowest value found | `κ*` there | All eight seeds |
|---|---:|---:|---|
| 2.2 | 0.78643 | 2.1612 | 0.78643 to 0.80122 |
| 2.76 | **0.74131** | 2.7529 | 0.74131, 0.74666, 0.75112, 0.75493, 0.76877, 0.76965, 0.77346, 0.77705 |

Earlier runs in `../qutrit-kappa-bridge/k6/`: 0.78445 at cap 2.2, 0.77610 at 2.5, 0.76863 at 2.7.

- **At the proved cutoff the statement is false.** Two six-ray sets with `κ* ≈ 2.753` fail 3/4.
- **At 2.2 it holds with margin 0.034** across sixteen runs in total.
- The crossing `κ_0(6)` is between 2.2 and 2.753. The earlier value 0.76863 at cap 2.7 was not a converged floor (0.74131 was found only 0.05 higher), so the crossing is not located more precisely than that.

### Whitening and polar pullback

- **Parseval base (float).** Lowest six-label lock value over six-ray Parseval frames: 0.83154 (8 runs of 500 evaluations, 0.83154 to 0.84668). Frames with a weight below 1e-4 were excluded, so the flagged-tetrahedron limit 0.79845 was not probed.
- **Distortion bound.** For unit `x, y` at angle `θ` and positive `S` with condition number `κ`, the angle `φ` between `S^{1/2}x` and `S^{1/2}y` satisfies `tan(φ/2) ≤ √κ · tan(θ/2)`. Sampled ratio over 200,000 draws: at most 0.999996, so it is sharp. I did not write out a proof here; it is the standard Wielandt-type angle bound.
- **Consequence.** A worst-case pullback keeps single-column leakage within 1/6 only if the whitened leakage is at most 0.0795 at `κ = 2.2` (whitened value at least 0.8808) or 0.0640 at `κ = 2.753` (0.9039). Parseval frames go at least as low as 0.83. **The analytic pullback cannot close Statement 2.**
- **Explicit pullback (float).** With polar bases of the whitened triples pulled back by `polar(S^{±1/2}Ũ)` and mixture weights and labels re-optimised:

| Six-ray set | `κ*` | Unrestricted lock | Whitened lock | Direct polar triples | Pullback |
|---|---:|---:|---:|---:|---:|
| Hesse line complement | 2.000 | 0.7910 | 0.8286 | 0.7581 | 0.7272 |
| Minimiser (cap 2.7) | 2.694 | 0.7686 | 0.8488 | 0.7419 | 0.7274 |
| Minimiser (cap 2.5) | 2.480 | 0.7761 | 0.8635 | 0.7462 | 0.7443 |
| Minimiser (cap 2.7) | 2.682 | 0.7764 | 0.8546 | 0.7303 | 0.7510 |

  Pullback fails 3/4 on three of four, including Hesse, while the full lock passes on all. Both directions agree to four digits. On 30 random sets with `κ*` in [1.5, 2.76] pullback and direct polar differ by +0.0003 on average and both pass everywhere.
- The Givens-tilt variant of the pullback was not tested.

## Verdict

| | Proved | Numerical |
|---|---|---|
| Statement 1: every nine-ray tight frame has six rays with `κ* ≤ κ_hi` | `κ_hi = 2.753` (cited theorem; complex case unchecked) | worst found 2.1142 reweighted, 2.3485 inherited |
| Statement 2: `κ*(Q_6) ≤ κ_hi` implies the six-label lock passes 3/4 | nothing | holds at 2.2 (floor 0.78445); fails at 2.753 (0.74131) |

The two do not meet. Two bottlenecks remain:

1. **Sharpen Statement 1 from 2.753 to below the crossing.** The numerics say `min_T λ_max(S_T) ≤ 0.5925`, which would give `κ ≤ 2.455` with inherited weights, and reweighting reaches 2.11. Uniform averaging is stuck at `τ* = 0.63674`.
2. **Prove Statement 2 at all.** It is a statement about six rays (16 real parameters) with no mechanism: worst-case angle distortion loses a factor `κ`, and explicit pullback fails on the hard sets.

## Files

- `trackA.py`, `trackA_max_tau.npy`, `trackA_max_inherited.npy`
- `verify_k6_bridge.py`, `verify_k6_bridge.pyz`
- `killtest.py`, `killtest_2.76.log`, `killtest_2.2.log`, `killtest_2.76.json`, `killtest_2.2.json`
- `pullback.py`, `pullback_exp1.log`, `pullback_exp2.log`, `pullback_exp2.json`
- `lock.py`, `kappa.py`: copies from `../qutrit-kappa-bridge/`
