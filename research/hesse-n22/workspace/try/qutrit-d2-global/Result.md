# Squared-determinant partition conjecture: refuted

**The conjecture is false.** On one exact equal-weight nine-ray Parseval frame, the matrix-marginal system with partition law `p_2(π) ∝ ∏ D_T²` is infeasible for every `v ≥ 13/20`. The exact upper bound is 0.623243168, below 3/4 and below `t_3 = (1 + 4cos(π/9))/6 ≈ 0.793128`. The certificate is replayed with rational arithmetic by `verify_d2_global.pyz`.

The statement in `../qutrit-partition-proof/Result.md` that the squared law "appears to bottom at Hesse" rested on eight optimiser runs that never visited this stratum. It is wrong. That file was not edited.

The first-power law and adaptive partition weights are not affected by this frame. The universal 3/4 theorem remains open.

Status labels: **exact** (rational arithmetic in the verifier), **float** (floating-point SDP or optimiser output).

## Stage 1: falsification

**The counterexample (exact).** Three near-coincident ray pairs lying close to an orthonormal basis, plus three more rays forming a fourth, nearly orthogonal triple:

| Feature | Value (float) |
|---|---|
| Overlap within each pair | 0.998, 0.9997, 0.9992 |
| Overlaps between different pairs | 0.11 to 0.17 |
| Overlaps among the last three rays | 0.264, 0.269, 0.309 |
| Overlaps between a paired ray and one of the last three | 0.51 to 0.59 |

Four partitions (`{6,7,8}` together with the ways of splitting the pairs into two near-bases) have triple-determinant products 0.7033 to 0.7039. Squaring gives each a weight of about 0.173, so 69% of the mass sits on four partitions. Labels 6, 7, 8 are then almost always measured together in one basis, although their rays are not orthogonal.

| Law at this frame | Visibility |
|---|---:|
| First power | 0.861619 (float) |
| **Squared** | **≤ 0.623243168 (exact)**; SDP primal and dual 0.623242 (float) |
| Cubed | 0.112885 (float) |
| Fourth power | 0.016772 (float) |
| Adaptive partition weights | 0.877257 (float) |

A further 2,500-evaluation descent from this frame reached 0.615269 for the squared law (float, still slowly decreasing; first power 0.862320 and adaptive 0.878194 at that frame). The true floor of the squared law was not determined; it is at most 0.623243168.

**How the certificate works (exact).** Data: Hermitian `W_i`, and for each triple `T` a Hermitian `Y_T` and reals `t_iT` with `Y_T + t_iT I − W_i ⪰ 0` for `i ∈ T`, checked by all seven principal minors. Then any unit-trace three-outcome measurement `X` on `T` has `Σ_i tr(W_i X_i) ≤ h_T = tr Y_T + Σ_i t_iT`. A feasible table at visibility `v` gives `v·a + (1−v)·b ≤ c = Σ_T m_T h_T` with `a = Σ tr(W_i P_i)` and `b = Σ tr(W_i)/3`, hence `v ≤ (c − b)/(a − b)`. The exact tight frame is enclosed by the archived Newton contraction (centre radius `1e-25`). The Gram determinants and masses are bounded by interval arithmetic over the 280 partitions.

**Other strata (float).** All survive at the squared power:

| Start | Squared-law minimum | Note |
|---|---:|---|
| Exactly reducible 1+2, all multiplicity patterns | 0.820216 | 9 runs agree; powers 1, 3, 4 give 0.820638, 0.819641, 0.818864 there |
| Two-pair record | 0.801746 | fourth power 0.748412 at that frame |
| Reducible best, joined 0.771, four pairs, near-coplanar, triple cluster | 0.820223 to 0.820269 | all flowed to the reducible minimum |
| Real random, real clustered, real three-plane | 0.830776, 0.833995, 0.829334 | real-restricted search; three-plane cubed value 0.698140 |
| Real start with complex search | 0.798772 | |
| Random complex | 0.793185 | returned to Hesse |
| Three pairs | **0.623242** | the counterexample |

The max-product limit `α = ∞` gives 0.3199 at the reducible minimum. Larger powers concentrate the law on fewer partitions. That is the failure mechanism, and it already shows at the fourth power on the two-pair frame (0.748412, below 3/4).

## Stage 2

- **Reducible matching collapse (exact).** For three copies of `e_0` and six planar rays, a triple has non-zero Gram determinant only with exactly one copy of `e_0` and two planar rays, where it equals `1 − |⟨q_a,q_b⟩|²`. Exactly 90 of 280 partitions can carry weight: 15 perfect matchings times 6. Checked on six rational frames. The minimum of the matching model, 0.820216, is float only; it was not proved.
- **`Z_2 ≥ Z²/280`** (exact on the same data; Cauchy–Schwarz).
- **Local minimality of Hesse under the squared law** remains a floating-point result (second-order form 0.073 on four directions, 0.127 on sixteen). It was not made exact. It is a local fact and is consistent with the counterexample, which is far from Hesse.
- The phased SIC curve was not certified.

## Stage 3

No global proof was attempted for the squared law, since the statement is false. Diagnostics recorded before the counterexample (float, `stage3_structure.py`):

- On Hesse, the SIC family and random complex frames the optimal blocks are rank one to three decimals and close to the polar basis (mass-weighted overlap 1.0000 at Hesse, 0.9865 on a random complex frame). At the reducible frame the blocks are not rank one and the overlap is 0.9154.
- The optimal witness is exactly along `P_i − I/3` at Hesse and drifts away on hard frames (cosine 0.61 at the reducible frame).
- On 240 frames near Hesse and random, `v − t_3` divided by the frame-potential excess `Σ|⟨ψ_i,ψ_j⟩|⁴ − 27/2` lay in [0.014, 0.047]. The counterexample shows no such bound holds globally for the squared law.
- The isotropic witness gives a cheap upper bound `U(E)` that equals `t_3` at Hesse to 15 digits. Its minimisation was stopped once the counterexample was found.

## What remains

- **First-power law:** archived numerical floor 0.789921. No frame below 3/4 was found, including the counterexample frame (0.861619). Unproved.
- **Adaptive partition weights:** 0.877257 at the counterexample frame. Unproved.
- Any fixed power above one is suspect: the concentration mechanism is generic.

## Replay

~~~sh
python3 -IS verify_d2_global.pyz
~~~

The bundle holds the certificate `counterexample.json.gz` and an unchanged copy of the archived `verify_primal.py`. `build_counterexample.py` regenerates the proposal (NumPy, Clarabel, CVXPY). Search scripts: `stage1_reducible.py`, `stage1_full.py`, `floor_d2.py`, `inspect_ce.py`. Frames: `candidate_three_pair.npy`, `d2_low_frame.npy`, `stage1_full_alpha2.json`.
