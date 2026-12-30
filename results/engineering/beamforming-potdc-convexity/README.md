# Is the POTDC beamforming curve convex?

**Status: disproved.** This entry gives exact counterexamples to Conjecture 1 of [Khabbazibasmenj and Vorobyov, arXiv:1212.3624](https://arxiv.org/abs/1212.3624).

- [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex)
- [Problem statement](problem.md) · [Full proofs](PROOF.md)
- [Research record](notes/research-record.md)

## The question

An antenna array combines signals with a set of weights. A robust design must work for the worst error in the signal statistics. The source reduces this design to a search over one number, α. Its algorithm goes downhill on a curve k(α). If the curve is convex, it has one valley and the search always finds the best design. The source conjectures this from numerical checks.

## Results

| Question | Answer | Evidence |
|---|---|---|
| Is k always convex? | No. It can also fail to be quasi-convex | Exact 2 × 2 example, written proof |
| When is k convex for commuting matrices? | Only when it is linear | Written proof |
| Can the algorithm stop far from the optimum? | Yes. This also occurs from the interval midpoint, the start in the source's simulations, when the interval comes from an optimal w₀. The loss has no upper bound | Written proof, exact checks, independent solver |
| Can a point source give a false minimum? | No | Written proof |
| Can a search be certified? | Yes, with a dual form of the lower bound in Section IV-B of the source | Written proof and floating-point code |
| Are false minima common? | No: 11 of 6000 array cases and 8 of 4000 random cases. Non-convexity is more common: about 2% and 25% | Numerical survey |

The smallest example is `R + γI = diag(1/2, 5)`, `Q = diag(1, 2)`, `η = 1/2`. The values are k(16/9) = 20/9, k(64/25) = 12/5 and k(4) = 2. The curve goes up and then down, so 16/9 is a false minimum.

## Limits

- The result is about the preprint. The full journal text (doi:10.1109/TSP.2013.2281301) was not read. Its abstract no longer mentions a conjecture. It claims a proof of global optimality if the error norm is sufficiently small.
- The first author's thesis (2013) proves convexity in a special case, which Theorem 2 contains. See the paper, section 3.
- The examples with a large loss are constructed, and their midpoint start uses an optimal w₀. They are not measured data.
- The survey and `global_solve.py` use floating-point arithmetic.
- PROOF.md, section 5, notes an apparent conflict with Theorem III.10 of arXiv:2604.14713v1. The authors have not been contacted.
- The proofs were checked by automated reviewers, not by a proof assistant or by an independent human referee.

## Replay

`python3 verify.py` runs the exact checks and needs only Python 3. `./verify.sh` runs everything and needs numpy, scipy and cvxpy. The recorded output is in [verification.txt](verification.txt).

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
