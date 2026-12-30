# LOGIC_PHYSICS-23: Conjecture 1

**Status: PROVED**

Source: Ionel Popescu, *Free Functional Inequalities on the Circle* (2017), [arXiv:1511.05274](https://arxiv.org/abs/1511.05274). Field: Probability & Potential Theory.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1. For Q ≡ 0, T (1/2) holds true.

## Result

Conjecture 1 holds: for Q = 0, T(1/2) holds on the circle for every Borel probability measure mu (atoms allowed), i.e. (1/2) W~_2(mu, alpha)^2 <= E(mu), with alpha the uniform measure and W~ the source's transport functional (7.1); the constant 1/2 is sharp. Proof: parametrise the transport by phi(x) = x - 2 pi F(x) on the target side. Then E(mu) = sum_{n>=1} |mu^(n)|^2/n, mu^(n) = -i n phi^(n), and W~^2 = Var H = sum_{n != 0} |phi^(n)|^2 = 2 sum_{n>=1} |mu^(n)|^2/n^2 (a closed-curve identity on the completed graph of F). Hence E - W~^2/2 = sum_{n>=2} (1 - 1/n)|mu^(n)|^2/n >= 0, with equality iff 2 pi f = 1 + a cos(x - x0), 0 <= a <= 1.

## Replay

Run from this folder:

```bash
read proof.md; python -I r2_verify.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
