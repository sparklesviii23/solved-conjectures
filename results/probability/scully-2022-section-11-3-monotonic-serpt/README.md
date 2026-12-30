# 180 · Scully, Section 11.3 - A finite counterexample to the monotonic SERPT factor two bound

**Status: Disproved**

In an unlabeled M/G/1 queue, monotonic shortest expected remaining processing time (M-SERPT) can have a mean response time greater than twice the Gittins mean.

The size law has 3,681 rational values. The arrival rate is one and the load is $1-2^{-96}$. The following bounds use exact arithmetic.

| Policy | Mean response time |
| --- | --- |
| M-SERPT | At least 620.393035 |
| SERPT | At least 617.778460 |
| Gittins | At most 308.445517 |

The upper bound uses a policy with 24 priority levels. This policy uses the service already received by each job. It has no access to the actual job size.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact calculation](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
