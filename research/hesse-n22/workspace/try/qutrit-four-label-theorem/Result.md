# Four-label lock: stress test, tilted bases, and the gap between the two halves

**Unrestricted `v_3 ≥ 3/4` is not proved.** The four-label conjecture survived a harder attack. Half 1 has one small certified region and no wide explicit one; Half 2 fails for every explicit region I could write down, although the true four-label lock passes on the cones that dodge them.

Status labels: **exact** (rational arithmetic, `verify_four_label.pyz`), **float** (floating-point SDP or optimiser output).

## Stage 1: the conjecture survived (float)

`stress.py` minimises, over nine-ray cones, the largest lock margin at `v = 3/4` among the 84 triples and 126 four-subsets. A negative value would mean every triple and four-subset fails. Eight CMA-ES runs of 1,000 evaluations:

| Start | Margin at start | Minimum margin | Max pair overlap at the minimiser |
|---|---:|---:|---:|
| Hesse | +0.01316 | +0.00965 | 0.5224 |
| Phased SIC | +0.01444 | +0.01107 | 0.5428 |
| Real clustered | +0.07568 | +0.01732 | 0.8289 |
| Two-pair record | +0.05170 | +0.01737 | 0.9807 |
| Real random | +0.06115 | +0.01785 | 0.8302 |
| Reducible split | +0.06538 | +0.01794 | 0.9995 |
| Three-pair collision | +0.07574 | +0.01905 | 0.9983 |
| Extreme weights | +0.07568 | +0.01958 | 0.9104 |

- No cone with negative margin was found. Together with the eight earlier runs in `../qutrit-tangent-key/` that is sixteen runs, 12,000 evaluations.
- No run went below the margin of Hesse itself, +0.007871 (four-label value 0.78148486).
- Hesse is **not** known to be the floor of the four-label lock: the lock-atlas reports a sampled four-label value 0.781473376, slightly lower. I did not reproduce that frame.
- The runs are short and unconverged. This is evidence, not a floor.

## Stage 2: Half 1

**Tilted bases at Hesse (float, `tilt.py`).** On a line-free Hesse four-subset the optimum is four orthonormal bases, one per triple, each with weight 1/4; every block is rank one.

| Column of a triple's basis | Fidelity to its own ray | Overlap with the fourth ray |
|---|---:|---:|
| The one "sacrificed" column | 0.79960 | 0.48719 |
| The other two columns | 0.88168 | 0.25640 |
| Polar basis, for comparison | 0.86209 | 0.36727 / 0.31637 |

- Each of the four labels is the sacrificed one in exactly one of the three triples containing it. Mean fidelity per label is 0.85432, below the polar value 0.86209, and the bias is zero. Polar bases have higher fidelity but non-zero bias, and reach only 0.7147.
- **No closed form was found.** Two families, `polar((I + κP_d)X)` and `polar((S_T + aP_d)^b X)`, match the optimal columns only to squared overlap 0.985.

**Certified four-ray ball (exact).** Any four rays whose projectors lie within operator distance 1/200 of the Hesse rays 0, 3, 5, 8, up to one common unitary, pass the four-label lock at 3/4. Proof: the lock-atlas exact witness gives `K_i M_i K_i ⪯ (11/200) I` with `tr M_i = 3/4`; moving the rays changes the compression by at most `2δ‖M_i‖ ≤ (3/2)δ`; and `11/200 + 3/400 = 1/16`, the cap at 3/4. This is a small ball, not a wide region.

**No wide explicit region (float, `region4.py`).** Lowest four-label value found inside each candidate box:

| Max overlap amplitude | Min triple determinant | Lowest value found |
|---:|---:|---:|
| ≤ 0.50 | ≥ 0.20 | 0.71208 |
| ≤ 0.55 | ≥ 0.20 | 0.66272 |
| ≤ 0.55 | ≥ 0.30 | 0.72183 |
| ≤ 0.60 | ≥ 0.30 | 0.68938 |
| ≤ 0.50 | ≥ 0.30 | 0.75229 |
| ≤ 0.50 | ≥ 0.10 | 0.75610 (unconverged: the first row, a subset of this box, is lower) |

- A uniform overlap cutoff with a determinant floor does not describe the passing region. With all six overlaps at most 0.50, as at Hesse, a determinant floor of 0.20 still allows 0.71208.
- Only the box "≤ 0.50 and ≥ 0.30" stayed above 3/4, by 0.002, in an unconverged run. I do not claim it.
- A scan of 2,500 random four-ray configurations (`sample4.py`) had suggested "≤ 0.55, ≥ 0.2" (36 samples inside, none failing). The targeted search refutes that.
- The second-smallest eigenvalue of the 4×4 Gram matrix is no better: 25 of 513 sampled configurations with that eigenvalue at least 0.5 fail.
- The three-ray region was not widened beyond the proved one-triple criteria.

## Stage 3: Half 2

**Explicit regions do not cover the cones (float, `coverage.py`).** Regions used: the three proved one-triple criteria (determinant at least 7889/11264; sum of squared amplitudes at most `(39 − 6√11)/64`; all amplitudes at most `(√88 − 1)/24`), and the four-ray box "≤ 0.55, ≥ 0.2".

- Six searches found cones avoiding every region by slack between 0.137 and 0.170.
- On the worst one (`dodging_cone.npy`), the true four-label lock passes on 79 of 126 four-subsets, best value 0.82343. Its best subsets have one overlap of 0.72 and smallest triple determinant 0.325, outside any uniform cutoff.
- The doubled trine with tripled flag avoids the naive three-ray cube and the four-ray box, but its triple (flag, two trine rays) lies in the proved widened region: amplitudes (0, 0, 1/2), determinant 3/4. Its true three-label value is 0.82932.

So the box used for coverage is doubly wrong: it contains failing configurations (Stage 2) and misses most passing ones (Stage 3).

**No combinatorial proof was attempted.** Without an explicit region that is both correct and wide, there is nothing to cover with.

## Verdict

1. **Stage 1.** The four-label conjecture survived. Lowest margin over sixteen runs: +0.00965, above Hesse's own +0.007871.
2. **Half 1.** The Hesse optimum is four tilted bases with one sacrificed column per triple and zero bias; no closed form. One certified region: the 1/200 ball around a Hesse line-free four-subset.
3. **Half 2.** Not closed, and not close. The true passing region of four-ray configurations depends on the Bargmann phases and on asymmetric overlap patterns; the explicit regions tested capture neither.

**Remaining gap, stated exactly.** Missing is a description of the set of four-ray Gram matrices on which the four-label lock passes at 3/4 that is (a) provable and (b) wide enough that every nine-ray cone contains a triple or four-subset inside it. The numerical evidence says such a set exists (the true lock passes on every cone tried); its shape is not a box in overlaps and determinants.

## Files

- `stress.py`, `stress.log`, `stress.json`: Stage 1.
- `tilt.py`, `hesse_tilted_bases.npy`; `sample4.py`, `sample4_1.json`; `region4.py`, `region4.log`, `region4.json`: Stage 2.
- `coverage.py`, `dodge.py`, `dodge2.py`, `dodging_cone.npy`: Stage 3.
- `lock.py`: the unrestricted lock SDP (copy of `../qutrit-tangent-key/lock.py`).
- `verify_four_label.py`, `verify_four_label.pyz`, `hesse_support.py` (unchanged copy of `../qutrit-lock-atlas/verify_hesse_support.py`).

~~~sh
python3 -IS verify_four_label.pyz
~~~
