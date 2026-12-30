# 84 · Polyanskiy–Wu, Section 5.3 - Support size of the Gaussian mixture maximum likelihood estimator

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

For a Gaussian location mixture with known unit variance and mixing law on $[-1,1]$, every exact nonparametric maximum likelihood estimator (NPMLE) on that interval has at most $O(\log n/\log\log n)$ atoms with probability tending to one.

If the support has too many points, the likelihood equations force a high empirical Hermite moment to stay bounded. A central limit estimate shows that this event has probability tending to zero. The same argument applies to all maximizing laws on the same sample.

Run **sh verify.sh** with Python 3 to check the Hermite moment identities in exact arithmetic. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
