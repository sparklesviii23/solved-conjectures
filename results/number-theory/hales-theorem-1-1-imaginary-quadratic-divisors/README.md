# 245 · Hales, extension of Theorem 1.1 - Divisors in a residue class in four non-Euclidean imaginary quadratic rings

**Status: Proved**

For $d=19,43,67,163$, all divisors in the prescribed residue class can be listed in $O(1+\log |N|)$ elementary operations when $|S|^3>|N|$ and the coprimality conditions hold. The bound counts arithmetic operations. It does not bound the number of bit operations by the same expression.

For each size interval, a short lattice vector gives a linear combination of a divisor and its cofactor. The residue of that combination is known modulo $S^2$. Only a bounded number of values must be tested. The next interval uses the basis from the previous interval. A bound on the total number of basis swaps gives the logarithmic running time.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Exact implementation and tests](verify.py) and [record](verification.txt)

Run `sh verify.sh` here. The code compares 112 small cases with exhaustive lists. It also checks $N=2^{90}$ and $S=2^{30}+1$ in each ring.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
