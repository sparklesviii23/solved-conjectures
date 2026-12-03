**Negative result: the gated arsenal LP does not certify the 3/4 subtarget.** The masters were restricted to cost tuples that survive the certified cuts, and their sampled obstruction still exceeds 1/12. The unrestricted bound v₃ ≥ 3/4 remains open, and the certified floor is still 177/250.

**exact.** Gate 0 checks, in rational arithmetic on four ℚ(i) Parseval frames with n = 4, 5, 7 and 9:
- the zero-mean and reweighting identities behind the columns;
- the mean normal projector Q_k/2 and the closed-form pair optimum used by B2;
- the barycenter cuts Ȳ ⪰ (43253/14278554) I and s_u < 7846024/2379759;
- the pair-merged grouping key `tuple(sorted(set(t)))`.

It rejects 6 of 6 injected mutations. It also audits the earlier conditional-Parseval duals: 30 of the 31 G1-summed dual rows sit on tuples that violate Equation (P). The certified minimum-trace cut at S = 1 is 651/10000, which is 1953/10000 at S = 3. A previously stated value of 19539/300000 is not supported by the archive.

**float.** Master A uses only columns that are affine or concave in the costs. Its sampled tuples satisfy (P), B2, the all-axis J_Y cut, the trace bounds and the maximum-weight bound. A Clarabel convex oracle maximises each row exactly over the costs on the worst frames. Even so, Master A crosses 1/12 by round 5. At round 30 its τ is 0.0947 with n up to 12 and 0.0918 with n ≤ 9. The full Master B, which also imposes the anisotropy gate, reaches 0.0906 and 0.0874. None of the masters had converged.

Every tuple in the dual supports has its own Gurvits expectation at most 0.058. So no single tuple fails; τ exceeds 1/12 because the same multipliers must serve all tuples. The adversarial tuples lie on the boundary where Equation (P) and B2 hold with equality.

**exact.** Seven certificates on the stored rows prove τ between 0.0874 and 0.0949 for every multiplier vector with max |x| ≤ 10⁴. The bounds stay above 1/12 for multipliers up to 2·10⁹. Each certificate rejects 3 of 3 injected mutations. These certificates concern the stored binary64 row coefficients; the rows themselves are float features of float tuples.

Stage 2 was not triggered. On the final n ≤ 9 multipliers of Master A, the augmented local domains still give row maxima of +0.47 on pairs and +0.92 on triples (float).

Files are in `try/qutrit-exact-arsenal-lp/` (local; not yet committed or released): `Result.md`, `logs/`, `certificates/`, `run1/`, `run2-n9/`.

Replay:

```
D=<abs>/try/qutrit-exact-arsenal-lp
cd /tmp && python3 -IS "$D/verify_gate0_identities.py"
cd /tmp && for f in "$D"/certificates/*.json; do python3 -IS "$D/verify_obstruction.py" "$f"; done
```
