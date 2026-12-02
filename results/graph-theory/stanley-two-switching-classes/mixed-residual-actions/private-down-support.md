# Stanley — private down excludes small odd-packet actions

In the previously established collision gauge, fix all packet selections except an odd packet O of size q≥3. Use the lower selected rank k=(q−1)/2, complementing the upper odd layer as in the private-down reduction. On a nonzero slice the private down operator is zero. Its positive and negative supports are each one orbit of the fixed-exterior stabilizer. Each such conditional orbit must have size at least 2^(k−1). Consequently a graph action on O with induced stabilizer order less than this cannot support a collision.

Here is a direct proof of the support bound, independent of graph structure. For a nonzero function f on k-subsets with D f=0, fix a k-set S0 with f(S0)≠0. Iterated down sums give Σ_(S⊃U) f(S)=0 for every proper U⊂S0, with the corresponding factorial factor nonzero; for U=S0 the sum is f(S0). Möbius inversion on subsets of S0 gives
  Σ_(S:S∩S0=T) f(S) = (−1)^(k−|T|) f(S0)
for every T⊂S0. Thus at least one supported S of the required sign occurs in each of the 2^k disjoint intersection patterns, with 2^(k−1) patterns of each sign. One signed orbit in the slice is an orbit under the exterior stabilizer because the underlying graph group preserves original packet identities.

## Singleton fibers in the coupled-label quotient

Suppose O's coupled-label quotient is a bijection O→F3^(2b), b≥1, with distinct independent label characters as proved earlier. No assumption on partner couplings, constant inter-fiber blocks or distribution of the b pairs among original packets is necessary. A nonzero fixed-exterior slice would have a stabilizer preserving every even selected set. It may permute the b sibling pairs, but for any such permutation its action on the two children of each pair is determined by their high/low occupancy. The chosen or omitted label in each triple must also go to the corresponding fixed-exterior label. In coordinates centered at these labels, there are at most two remaining label permutations per triple. Thus the induced action on O has order at most 2^(2b) b!, since the quotient is bijective and its affine coordinates are precisely the physical labels. But q=9^b, and
  2b + log₂(b!) ≤ 2b + b(b−1)/2 < (9^b−3)/2 = k−1
for every b≥1. The last inequality follows at b=1 and then by differences (the right side increases by 4·9^b). This contradicts the support bound. In particular every singleton-fiber odd label quotient is excluded in this graph gauge, without the prior partner valuation or coprimality hypotheses.

## Normal regular odd-packet actions

More generally, any O with q≥81 whose induced graph action normalizes a regular subgroup R is excluded. Its action embeds in the normalizer of R, which has size q|Aut R|. A finite group of odd order q has a generating set of at most log₃ q elements: each additional generator increases the subgroup order by index at least three. Therefore the order is bounded by q^(1+log₃ q). This is strictly smaller than 2^((q−3)/2) for q≥81: at 81 the exponent in base two is <35 versus 39, and the derivative of (q−3)/2−(1+log₃ q) log₂ q is positive for q≥81 (the subtracted derivative is (1+2 log₃ q)/(q ln2), decreasing there and below 1/2). In the common regular prime-fiber case with p≡11 mod12, the already established split regular C_p×V on O is normal in the induced graph action, with q≥99. Hence that whole case is excluded without the cyclic-character, partner valuation or external-block guards. This remains a scoped theorem in the private-down collision gauge; arbitrary primitive fiber actions need not normalize a regular subgroup.

Next seek a structural order bound for nonregular odd packet actions with imprimitive label fibers, using local normal quotients. The unrestricted conjecture remains open.
