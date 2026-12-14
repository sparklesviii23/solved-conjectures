# Adjacent drops in permutations avoiding 123

For every length `n` and integer threshold `r ≥ 0`, the recurrence below counts permutations avoiding 123 by their number of adjacent drops greater than `r`. The usual `r = 1` distribution is prior work; see [Elizalde–Rivera–Zhuang, Section 2](https://arxiv.org/html/2408.15111v2#S2).

## Proof and recurrence

The left-to-right minima of a permutation decrease. The other entries decrease if and only if the permutation avoids 123. An increasing pair of nonminima gives a 123 with a smaller entry preceding the first. Conversely the last two entries in a 123 occurrence are nonminima.

For each subset of values that contains 1, take its elements as the proposed left-to-right minima and list them in decreasing order as `A`. List the complementary values in decreasing order as `B`. Every avoider for that subset is a shuffle of the two lists. The first entry must be the first entry of `A`. At any subsequent step the next entry of `A`, if present, is below the current minimum and is legal. The next entry of `B`, if present, is legal exactly when it is above the current minimum. These conditions are sufficient: they give exactly the prescribed set of minima and ensure that both subsequences decrease. Each avoider determines its subset and its shuffle uniquely.

Use a grid state `(i,j,f)`, with `i,j` the entries used from `A,B`, and `f` the list that supplied the last value. Start with weight 1 at `(1,0,A)`. Extend to each legal next entry of either list. Multiply by `t` exactly if the last value minus the new value is greater than `r`; otherwise keep the weight. Add weights entering the same state. Sum the weights at full consumption over both last-list choices and all subsets. The empty permutation contributes 1 separately.

For each of the at most `2^(n−1)` subsets there are `O(n²)` grid states, two possible extensions per state, and `O(n)` coefficients. The computation therefore uses `O(n³ 2^n)` integer operations for the entire polynomial. This is a weighted aggregation of shuffles, not a closed form or a polynomial-time algorithm.

## Replay and scope

Run `node verify_123.js`. The replay compares 55 complete distributions through length nine with direct permutation enumeration. For `n=6, r=2` the polynomial is `31 + 75t + 25t² + t³`.

This completes the six singleton classes of length-three forbidden patterns in this entry, alongside the fifteen pair classes. It makes no claim to a general solution of [Problem 4.3](https://arxiv.org/html/2408.15111v2#S4.SS1), priority, or Lean formalization.
