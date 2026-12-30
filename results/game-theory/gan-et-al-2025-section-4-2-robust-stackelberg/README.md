# 228 · Gan et al., Section 4.2 - Constant additive hardness for robust Stackelberg values under the Exponential Time Hypothesis

**Status: Proved**

The lower bounds assume the deterministic Exponential Time Hypothesis (ETH). For each fixed tolerance $0<\delta<1$, an additive error of $1/100$ requires more than $N^{o(\log N)}$ time, where $N$ is the input length in bits. This matches the order of the exponent in the published approximation scheme at fixed accuracy.

The reduction assigns an error-correcting code to each block of a Boolean formula. Two different supported assignments to the same block disagree on many code positions. At least one follower response then gives the leader a fixed loss. The strict response cutoff is essential.

At $\delta=1$, a separate argument under ETH rules out a deterministic polynomial-time approximation scheme. At $\delta>1$, every follower action qualifies and a linear program computes the value exactly.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks include exact equality at the cutoff and a small inconsistent instance at tolerance one.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
