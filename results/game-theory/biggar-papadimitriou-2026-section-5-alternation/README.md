# 203 · Biggar and Papadimitriou, Section 5 - A stable seven-profile cycle with two consecutive row switches

**Status: Disproved**

In this four-by-three game, the row player changes from row 0 to row X and then to row 1.
Column 0 stays in play during both changes.
The cycle is stable under best-response dynamics and replicator dynamics in payoff space.

## Cycle

$$
(0,0)\to(X,0)\to(1,0)\to(1,1)\to(2,1)\to(2,2)\to(0,2)\to(0,0).
$$

The extra row divides one switch into two. Its payoffs preserve the return map for the column scores.
The proof gives an open set of initial scores with the same sequence and the same normalized limit set.

## Files

- [Conjecture and source](problem.md)
- [Written proof and payoff matrices](paper.pdf) and [TeX source](paper.tex)
- [Exact calculation](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder.
The program computes best-response switches from the matrices.
The paper gives the separate limit argument for replicator dynamics.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
