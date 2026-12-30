# 242 · Walsh and Warnaar, Conjecture 8.2 - Core independence in the elliptic modular Nekrasov–Okounkov formula

**Status: Proved**

For each positive integer $r$, the elliptic sum over partitions with a given $r$-core has the same value for every core. The equality holds coefficient by coefficient in $T$ and $p$.

The proof fixes the size of the quotient. Each core gives a smooth space of ideals. These spaces resolve the same symmetric power of a cyclic quotient surface. The equivariant elliptic class gives the same sum on each resolution. The proof uses the crepant resolution formula of Mikosz and Weber.

This is the elliptic question in Section 4.4.3 of Ferlinc and Wen. The result concerns the dependence on the core. It does not give a new product expansion.

- [Problem and references](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite check](verify.py) and [record of the check](verification.txt)

Run `sh verify.sh` here. The check compares coefficients through $T^4$ and $p^4$ for $1\le r\le 5$ and cores of size at most seven. It uses two finite fields. It tests the sum directly and does not verify the geometric argument.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
