# GEOMETRY-39: Conjecture 0.3

**Status: PARTIAL**

Source: Cristian Anghel, Iustin Coandă, Nicolae Manolache, *Globally generated vector bundles on P^n with c1 = 4* (2013), [arXiv:1305.3464](https://arxiv.org/abs/1305.3464). Field: Algebraic Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let E be a globally generated vector bundle on P^n, n ≥ 2, with 1 ≤ c1 ≤ n − 1, such that H^i(E*) = 0, i = 0, 1. Then one of the following holds : (i) E ≃ A ⊕ P(B), where A and B are direct sums of line bundles on P^n, with c1(A) + c1(B) ≤ n − 1, and such that H^0(A*) = 0, H^0(B*) = 0 ; (ii) n ≥ 3 and E ≃ Ω_P(2) ; (iii) n ≥ 4 and E ≃ Ω_{P^{n−2}}(n − 1).

## Result

The classification statement is proved whenever 2 c1 <= n (every n >= 3), a new range (e.g. (n, c1) = (12, 6), (14, 7)), and the remaining cases are reduced to c1 = n - 1 with n >= 7 (first open case: P^7, c1 = 6). Proved: for a globally generated E on P^n and 1 <= i <= n-2, H^i(E(s)) = 0 unless -c1 <= s <= c1 - n - 1 (Griffiths vanishing on the projective bundle); hence for 2 c1 <= n every normalised E is A + P(B) and every globally generated bundle of rank < n splits (Evans-Griffith, Horrocks); type (i) holds exactly when the intermediate cohomology vanishes inside the window; and the statement for (n, c) implies it for (n+1, c) when n >= 4, which with the known cases c1 <= 5 leaves only c1 = n - 1, n >= 7. No counterexample among 21,956 homogeneous bundles (n = 3..10) or null-correlation, Steiner and Omega^p(p+1) bundles. Round 2 (independently checked; partly uses the Boij-Soderberg theorem): in the boundary case the conjecture holds when the intermediate cohomology is concentrated in the first (resp. last) row of the window with a generation condition, and for every bundle of rank 2 (or whose P(E) has rank 2) when n >= 4; 222 of 228 candidate cokernels/kernels of maps between sums of Omega^k(k+1) on P^7-P^9 are excluded rigorously.

## Replay

Run from this folder:

```bash
read answer.md; python3 bwb_search.py 10 4 10; bash r2/replay_r2.sh
```
