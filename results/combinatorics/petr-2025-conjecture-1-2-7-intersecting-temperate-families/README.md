# 307 · Petr, Conjecture 1.2.7 - Maximum size of intersecting temperate families on an even ground set

**Status: Partially proved**

The proof gives the exact maximum for **all sufficiently large** $k$ and for $k=2,3$. It also gives the maximum for **every** $k\ge2$ if all members have size at least $k$. This includes the three-rank question on page 48 of the thesis.

The unrestricted proof gives no explicit cutoff. A finite range starting at $k=4$ still needs a proof or a check. The argument does not assert uniqueness.

## Result

An intersecting family has no two disjoint members. A temperate family has at most $|A|$ proper members inside each member $A$. In the cases above, the largest such family on $2k$ points has size

$$
\frac12\binom{2k}{k}+\binom{2k}{k+1}+\binom{2k-1}{k+2}.
$$

The lightning construction gives the lower bound. The upper bound uses averages on two consecutive ranks of the subset lattice. A count on a random chain and its reverse treats the smaller and larger sets.

## Source and evidence

- [Problem statement and attribution](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)
- Jan Petr, [Colourings, dominating sets and wreaths](https://www.repository.cam.ac.uk/bitstreams/6cb328d0-6f50-4e7b-9c7e-25c7f12d4d57/download), Conjecture 1.2.7 and Section 3.2. Chapter 3 is based on joint work with Pavel Turek.

Run `sh verify.sh` here. It checks small examples, spectral factors and counting identities. The general claims depend on the written argument. Independent review is welcome.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
