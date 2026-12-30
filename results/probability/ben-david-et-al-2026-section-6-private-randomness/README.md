# 166 · Ben-David et al., Section 6 - Private random bits for proper positive-only learning

**Status: Proved**

In the worst case over properly learnable classes with dual VC dimension at most $D\ge2$, the minimum number of private fair bits is

$$\log_2\!\left(\frac{D}{\varepsilon\delta}\right)+O(1).$$

The additive constant is absolute. The learner can use any finite uniform sample bound. The input is an unordered multiset of positive examples.

For the lower bound, a hypothesis asks whether a small vertex cut blocks a specified vertex in a directed graph. One distribution makes every training example identical. Even a very large sample then supplies no random bits.

The worst-case qualification matters. Some classes need no private bits. The proof gives an exact test in terms of finite populations for a specified class. It states the measurability conventions and the finite-bit model.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
