# Sharp preset-bias complexity for a two-pixel coherent receiver

**Original question.** For a guarded two-pixel coherent receiver, how many preset biases are necessary and sufficient to achieve inverse-square-root exposure precision?

**Research thread:** [Research thread #40](https://github.com/sparklesviii23/solved-conjectures/issues/40).

**Proved in the stated receiver model** · Sharp measurement-design theorem · Mathematical Physics · Verified 2026-12-02

For guarded two-window quadrature data with stable unknown within-pixel brightness, a finite fixed menu admits exact aliases; order log(T)/log log(T) distinct preset biases is necessary and sufficient for inverse-root exposure RMS. A written supplement treats bounded bias-induced shape changes. No detector or detection is validated.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Source manuscript](PAPER.md) · [Bounded-response supplement](bounded-response.md)

Question posed by Pomirleanu Vlad-Andrei in Two-pixel coherent receiver model, This work (2026), Sections 1–3.

## Statement

In the model defined in the paper, the uniform RMS is at least $c\max(T^{-1/2},\exp[-C K\log(K+1)])$ for every predetermined $K$-value menu in a bounded range. A deterministic equal-dose design with $K=O(\log T/\log\log T)$ attains $O(T^{-1/2})$ when a fixed safe bias margin is available.

Also proved in the paper:

- With L¹-bounded bias response η, the continuum nonadaptive rate and sharp setting budget are proved in [the bounded-response supplement](bounded-response.md).

## Research log

The [research log](RESEARCH-LOG.md) covers the wideband aperture-edge result and the [sharp fixed-band polynomial calibration penalty](polynomial-calibration-proof.md). These extensions have separate assumptions and do not change the original result, the Lean audit, or the absence of hardware validation.

## What each part rests on

| Part of the proof | Evidence |
|---|---|
| Stable-profile minimax upper and lower bounds | Written proof |
| Bounded profile response rate and preset-menu order | Written proof in the bounded-response supplement |
| Integer Fourier reproducer cutoff and exact no-alias index test | Lean kernel and exact rational replay |

## Verification

Lean 4.19.0 (core and Std, no Mathlib) compiles every module with warnings as errors. Lean scope: supporting discrete interpolation lemmas only.

```text
'TwoPixel.cutoff_flat' depends on axioms: [propext, Quot.sound]
'TwoPixel.cutoff_middle' depends on axioms: [propext, Quot.sound]
'TwoPixel.cutoff_zero' depends on axioms: [propext, Quot.sound]
'TwoPixel.no_alias' depends on axioms: [propext, Quot.sound]
```

The Python replays check exact rational Fourier arithmetic, bounded-response stencil identities, and within-pixel phase transport; separate numerical smoke tests are marked. Lean checks four supporting arithmetic lemmas; neither the analytic minimax argument nor the apparatus model is formalized.

Review status: Not externally refereed; no priority claim.

## Reproduce

From the repository root:

```sh
bash results/mathematical-physics/axion-two-pixel-bias/verify.sh
```

[Back to the catalog](../../../README.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
