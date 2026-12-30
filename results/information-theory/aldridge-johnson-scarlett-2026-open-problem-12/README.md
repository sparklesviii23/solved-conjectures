# 213 · Aldridge, Johnson and Scarlett, Open Problem 12 - Exact rate for adaptive group testing with symmetric noise

**Status: Proved**

For a uniform set of $k=\lfloor n^\theta\rfloor$ defectives and independent flips of probability $\rho$, the optimal rate in bits per test is

$$
\max_{0\le q\le 1}\min\bigl\{h_2(\rho+(1-2\rho)q)-h_2(\rho),\ (1-\theta)qD\bigr\},
$$

where $h_2$ is binary entropy and $D=(1-2\rho)\log_2((1-\rho)/\rho)$.

The upper bound uses the frequency of positive noiseless tests in two comparisons. One bounds the information about the unknown set. The other deletes one random defective and compares the two transcript laws.

Four stages approach the bound with a fixed maximum number of tests. After screening bins, the second stage makes at most one guess in each selected bin. The third stage finds missed defectives outside the guesses. Only guesses from bins containing missed defectives need a final check.

- [Question and noise model](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The finite checks cover the likelihood identities, deletion counts and the correction rule. The asymptotic bounds are in the proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
