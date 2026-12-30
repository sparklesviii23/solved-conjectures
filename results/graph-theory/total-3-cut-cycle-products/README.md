# Total 3-cut complexes of cycle products

Credit: **sparklesviii**

## Source and result

[Question 7.1 of Agarwal, Basak, Dubey, and Ghosh](https://arxiv.org/html/2612.18071v1#S7.SS2) asks for the homotopy types of total cut complexes of two families of cycle products.

For the cut parameter 3, each product (C_n \square K_m) or (C_n \square P_m), with (n,m\ge3), gives a wedge of spheres of dimension (nm-6). The written proof gives the exact number of spheres. For example, (C_6 \square K_3) gives 73 spheres of dimension 12. The result does not cover larger cut parameters.

## Files and checks

- [Written proof](dec14-total-proof.md): Gives the integral homology computation and the homotopy argument.
- [Exact replay](dec14-total-verify.py): Checks the formulas and integral homology on finite examples. Run with `python3 dec14-total-verify.py`. Do not disable assertions.
- [RankArithmetic.lean](RankArithmetic.lean): Checks the rank cancellation and formula substitutions over the rationals. It does not formalize the integral homology or the homotopy argument.
- [Verification log](verification.txt): Records the checks.

For Lean, run `lake update`, `lake exe cache get`, and `lake env lean RankArithmetic.lean`. No priority claim is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
