# Pass 20 addendum: two necessary 24-pebble chain failures at (5,5)

In the notation of 20.md, assume target (5,5) and a 64-stock configuration fails. The inequality

    n+Σh(Pᵢ) ≤ 32,  n=|B|+|p(Y)|,  Pᵢ at rows 4,6,8,

still holds. Thus in either orientation, the three-row chain 1–7–5 receives at least 24 pebbles and must fail at (5,5). More precisely its rows are

    R₁+p(R₂), R₇, R₅+Σ_{i∈{4,6,8}}p(Rᵢ).

Use either all original rows R or all original columns R in this expression; neither conditional strategy spends stock for the other. The chain itself has eccentricity five, so this is not yet a full solution. In fact 31 stones at its far corner (1,2) alone cannot reach (5,5).

**Proof.** Set t=5. The legal greedy lower bound sends pairs on 2 to 1, then on 1 to 7, and independently pairs on 3 to the neighbors 4,6,8 of 5 (fill odd entries first, then pool). Send all available neighbor pairs to 5. The memoized search covers all other legal internal moves when this fails. Mass 16 suffices to make two by explicit check. Let F be all row stocks failing two; need is as in pass 20. For any proposed X=B+p(Y), the gift p(X) itself must fail to reach two at 5 or the parent solves, so p(X)∈F. Enumerating all of F with all parity masks lists every possible X without assuming a mass bound on the initial configuration. For every such X there is u reachable by ≤8 internal moves with either need(p(u))=0 or n+3(need(p(u))−1)≤32. Keys are used only for row tests of mass ≤16 and packets of mass ≤19, not directly on X. Every unsolved configuration therefore obeys n+3h(Pᵢ)≤32 for each parent separately, so n+Σh(Pᵢ)≤32. The proof of pass 20 now discards row 3, forwards from 2 to 1 and from 4,6,8 to 5 at total loss ≤40, proving the asserted necessary conditions.

**Standalone replay:** [5,2968,759808,2900,8] for column, failing stocks, tested X, X needing moves, maximum depth.

[JavaScript listing 1](../checks/20_corner-1.js).

