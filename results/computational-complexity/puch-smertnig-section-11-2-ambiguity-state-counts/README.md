# 281 · Puch and Smertnig, Section 11(2) - Sharp state counts for finitely and polynomially ambiguous rational weighted automata

**Status: Proved**

[Problem and source](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

For minimal invertible inputs of dimension $d$, the two worst-case state counts are equal. The replacement automaton can have singular transitions.

For each $r$, let $b(r)$ be the largest minimum orbit size on rational lines for a finite subgroup of $\mathrm{PGL}_r(\mathbb Q)$. The exact answer is $B(0)=0$ and

$$B(d)=\max_{1\le r\le d}\bigl(b(r)+B(d-r)\bigr).$$

The proof gives a finite procedure to determine the coefficients $b(r)$. Its bounds are large. The first two values of $B$ are 1 and 12. In the second example, a projective dihedral group of order 12 acts freely on the rational lines.

Run **sh verify.sh** with Python 3 to check the dimension-two example and small path-count matrices. The checks do not run the general enumeration or certify the proof. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
