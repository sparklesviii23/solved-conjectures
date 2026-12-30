# 161 · Suwama, Question 1.2.19 - Trace-zero matrices over Dedekind domains are single commutators

**Status: Proved**

For a Dedekind domain $R$ and $n\ge3$, each trace-zero matrix in $M_n(R)$ has the form $XY-YX$ over $R$.

The proof constructs a first factor that is cyclic over every residue field. It splits a projective module into ideal summands and uses two auxiliary ideals to control the primes where a map between summands is not invertible. The trace equations then give the second factor by a local calculation.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Local algebra tests](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the matrix identities and local cases on small examples. The proof of the global construction uses ideal classes and the Chinese remainder theorem.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
