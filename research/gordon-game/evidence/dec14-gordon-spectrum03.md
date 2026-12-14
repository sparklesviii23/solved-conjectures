# Gordon: the terminal-depth constraints of early winning strategies

Research note. This is a property of **all** Black winning strategies at the indicated small primes, not a new prime computation or an extrapolation to arbitrary primes.

Write r for the number of unused nonzero increments at termination, so that p−1−r moves have been made. Consider arbitrary deterministic perfect-information winning strategies for Black, and for each strategy the set of r attained over all White continuations. For each displayed prime, this family of sets has a unique **least element under inclusion**, as follows:

    p = 7,11       {2}
    p = 13,17      {2,4}
    p = 19         {2,4,6}.

For example at p=19 no Black winning strategy can avoid any of the lengths 12,14,16 among the plays it must handle, even if the strategy is allowed to use length 10. One strategy never needs any other length. More generally an imposed set of allowed Black winning lengths can be guaranteed exactly when it contains the lengths displayed for that prime, converting r to p−1−r.

Proof. For odd p, r=0 is impossible: the sum of all nonzero elements is zero, so the starting point would be repeated. At an end the current v has (v+D)∩Q empty, where D is unused increments and Q unvisited points, both of size r. Hence 2r≤p. A Black win has even r by parity. Let U be all positive even r≤p/2. For any subset Z of U, modify the payoff so that Black must force terminal r in Z. At a terminal board the Boolean value of the assertion is simply [r in Z]. At a Black turn take OR over child values; at White take AND. A board with r<min Z can return False immediately by monotonicity. White's opening may be fixed to +1 by nonzero scaling, which preserves the length payoff.

The exact finite check enumerates this recurrence for each listed candidate Z₀ and for each U minus one element of Z₀. The candidate itself returns True; each deletion trial returns False. This proves both inclusions by monotonicity of forcing under enlarging the allowed set. At p=3 and p=5 even the full allowed set returns False, as a sanity check.

Replay: python3 -B dec14-gordon-spectrum03.py with assertions enabled. Uses ordinary v, bitmasks, and standard-library LRU memoization. At p=19 the four trials visit 2,135,744 / 1,153,721 / 835,329 / 3,228,671 cache misses in the given order. An independent implementation in negative coordinates with the current determined from the remaining costs agreed on all the p=19 verdicts. Memoization loss only recomputes subtrees; no unverified lookups or dominance pruning are used.
