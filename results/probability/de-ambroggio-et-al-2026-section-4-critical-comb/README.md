# 214 · De Ambroggio et al., Section 4 - Infinite collisions on random combs at the critical exponent 1/3

**Status: Proved**

Attach a vertical path of random length to each integer. The lengths are independent with a common tail asymptotic to $Cz^{-1/3}$. For almost every such comb, two independent simple random walks from the origin meet infinitely often with probability one. Infinitely many meetings occur on the horizontal axis.

The proof counts meetings at a set of sites of positive density. Near each of these sites, enough long teeth occur at every large scale. A discounted Green function gives a lower bound for the expected number of meetings. It also bounds the expected number of further meetings after each one. The two bounds give positive probability. Recurrence of a single walk and a parity argument give probability one.

- [Question, assumptions and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks use exact arithmetic on finite combs. The estimates for infinite combs are in the proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
