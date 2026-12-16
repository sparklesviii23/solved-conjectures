# ALGEBRA-4: Problem 2

**Status: PARTIAL**

Source: A. L. Agore, G. Militaru, *Crossed product of groups. Applications* (2008), [arXiv:0805.4077](https://arxiv.org/abs/0805.4077). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let H, G and K be three groups and (H, G, α, f) and (H#^f_α G, K, β, g) two crossed systems. Under what circumstances do two crossed systems (G, K, β′, g′) and (H, G#^{g′}_{β′} K, α′, f′) and an isomorphism of groups (H#^f_α G)#^g_β K ≅ H#^{f′}_{α′}(G#^{g′}_{β′} K) exist?

## Result

Criterion via the source's Theorem (E = H #_alpha^f G iff H is isomorphic to a normal subgroup with quotient isomorphic to G): for E = (H # G) # K, the required systems and isomorphism exist iff E has a normal subgroup N isomorphic to H such that E/N has a normal subgroup isomorphic to G with quotient isomorphic to K. A checkable sufficient condition: the weak action of K on H # G maps H x {1} into itself; then H is normal in E, (H#G)/H = G is normal in E/H with quotient K, so E = H # (G # K). This is close to a restatement and gives no condition purely in terms of (alpha, f, beta, g) beyond the sufficient one.

## Replay

Run from this folder:

```bash
(argument only)
```
