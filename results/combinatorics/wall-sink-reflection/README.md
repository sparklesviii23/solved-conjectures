# Wall–sink reflection for additive subtraction

**Status: proved for every \(1\le a<b\), at every heap size.** In the additive subtraction game with moves \(a,b,a+b\), the normal-play wall nimber is the reflected periodic sink nimber with colors \(0\) and \(2\) exchanged:
\[
 w(x)=\sigma\bigl(s^+(-b-x)\bigr),\qquad x\ge0,\quad \sigma=(0\ 2).
\]
Here \(s^+\) extends the **positive** sink heaps periodically using representatives \(1,\ldots,p\). This notation does not evaluate the original sink game at negative heap sizes.

This proves Equation (3) of [Bhagat, Larsson, Manabe and Yamashita, *Additive Sink Subtraction*](https://arxiv.org/html/2601.18715v3#S1). It uses the source's outcome translation (1) and sink periodicity (Theorem 3), not its conjectured nimber relation or a closed formula for losing positions. The primitive quadratic wall formulas of [Larsson and Manabe](https://arxiv.org/abs/2603.10414) are complementary prior work. No priority claim is made.

- [Proof](proof.md)
- [Exact replay](verify.py)
- [Verification log](verification.md)

The Python replay checks all heaps for each tested ruleset by combining an exact prefix check with a deterministic recurrence window. The unrestricted parameter result is proved in the text, not by finite sampling or Lean.

[Research Issue #46](https://github.com/sparklesviii23/solved-conjectures/issues/46)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
