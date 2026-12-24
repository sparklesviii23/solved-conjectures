# B-BC-2: Conjecture 3.16(1),(2) of Bordianu–Cimpoeaş (arXiv:2411.10844) — status

Date 2026-12-23. Not peer reviewed.

The claims are
- (2) hdepth(I_n) − hdepth(J_n) ∈ {0, 1};
- (1) hdepth(S/I_n) − hdepth(S/J_n) ∈ {0, 1}.

## Result

| | statement | status |
|---|---|---|
| (2) | for all n ≥ N₂ (an unspecified threshold) | **proved** (from B-BC-3/proof_H.md) |
| (1) | for all n ≥ N₁ (an unspecified threshold) | **proved modulo the unfinished R4 sweep** of B-BC-3/proof_quot.md |
| (1), (2) | for 3 ≤ n ≤ 3019 | **verified exactly** (B-BC-1/numerics.md, big integers, all k) |
| (1), (2) | for 3019 < n < N | **open**: N₁ and N₂ are not explicit |

So part (2) is proved for all but finitely many n. Part (1) is the same, except that it still waits on the R4
certificate sweep. In both parts the exceptional n are not yet bounded.

## Proof for large n

Let X, Y be the path and cycle module of the same kind: (I, J) or (S/I, S/J). Let P_n = c0 n + c1^X and δ = c1^X − c1^Y.
- For ideals, δ = δ_I = 0.15463 (proof_H.md).
- For quotients, δ = δ_Q = 0.35836 (proof_quot.md).

Fix η = 0.002. By Theorem 1 of proof_H.md and Theorem Q of proof_quot.md, the following holds for n ≥ N:

    ⌊P_n − η⌋ ≤ h_X(n) ≤ ⌊P_n + η⌋,   ⌊P_n − δ − η⌋ ≤ h_Y(n) ≤ ⌊P_n − δ + η⌋.

For both pairs, 2η ≤ δ and δ + 2η < 1. Hence

    h_X − h_Y ≥ ⌊P_n − η⌋ − ⌊P_n − η − (δ − 2η)⌋ ≥ 0,
    h_X − h_Y ≤ ⌊P_n + η⌋ − ⌊P_n + η − (δ + 2η)⌋ ≤ 1.

Both inequalities hold for n ≥ N. ∎

## Why the threshold is not explicit, and what would close the gap

N depends on the constants in the local saddle lemmas (proof_H.md Lemma 5 and proof_quot.md Lemma Q5). Those
lemmas use compactness. N also depends on the uniform Laplace step on the main arc in proof_quot.md R3. The
certificates themselves are written for n ≥ 10⁵ (ideals) and n ≥ 10⁶ (quotients).

Closing the gap needs three things:
- explicit third-derivative and arc bounds in those lemmas, which can be done with the same interval tools;
- an explicit N from them;
- an exact verification for 3019 < n < N.

That last step is the obstacle. The exact check costs about O(n²) big-integer operations per n. B-BC-1's run took
about 45 minutes for 2001 ≤ n ≤ 3019. So N must come down to the order of 10⁴ before an exact check is practical.
The present margins (≥ 4.8·10⁻⁴ in R3 for ideals) suggest that explicit constants would give N around 10⁵ or
more.

The large-n numerics in B-BC-3 (`hdL_main.jsonl`, written by another job) are consistent with both claims above
n = 3019. They are windowed computations, not a certificate.
