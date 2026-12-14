# Quadratic strong substitutability under signal garbling

Yiling Chen, *Operational Characterizations of Informational Substitutes and Complements*, [EC 2026 problem, Research Goals 3–4](https://github.com/aieconcs/econcs-bench/blob/main/informational-substitutes-complements/PROBLEM.md). This entry uses the quadratic decision question in the supplied problem set.

The input is a finite rational joint law of $(E,A,B)$. Write $V(X)=\mathbb E\|\Pr(E=\cdot\mid X)\|_2^2$. Test whether

$$V(B,A')-V(A')\ge V(A,B)-V(A)$$

for every randomized garbling $A'$ of $A$ that retains the common deterministic information $A\wedge B$, and whether the same statement holds after exchanging $A$ and $B$.

Give a polynomial-time decision method in the rational bit model or establish a complexity obstruction.
