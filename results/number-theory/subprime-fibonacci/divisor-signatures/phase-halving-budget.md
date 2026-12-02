# Growth budget for entire halving phases

**Pomirleanu Vlad-Andrei · 2 December 2026**

In a positive primitive orbit, a maximal run of h halvings beginning at an unequal odd–odd pair ends at an odd–even pair. The next two nonhalving steps have odd sums and odd outputs, so they take it through even–odd back to odd–odd. The final pair cannot be (1,1): the predecessor would be (e,1) of odd sum e+1≥3, and neither an undivided prime nor a composite divided by its least factor yields 1. Thus the next halving run exists. Primitivity persists, since the new state's gcd divides the preceding pair's gcd.

Let p,q be the consecutive pair of nonhalving labels, with 1 denoting an undivided prime. Put V=a+2b and z=b−a. A halving keeps V fixed and sends z to −z/2, so h is the 2-adic valuation of the starting difference. Hence V>2^h and at the end of the gap |z|/V<2^(−h). The two nonhalving steps change V to (a+b)/p+2(b+(a+b)/p)/q, giving
`V_new/V = ρ(p,q)+(2p−q−2)z/(3pqV)` with `ρ(p,q)=2(p+q+2)/(3pq)`.
The relative correction is less than 2^(−h), so its contribution to log growth is at most 2·2^(−h) in absolute value. It follows at every phase j that
`h_j log 2 < log V_seed + ∑_(i<j) log ρ(p_i,q_i) + 2∑_(i<j)2^(−h_i)`.

No nonempty finite word of nominal multipliers is exactly neutral: their numerators are divisible by four and their denominators are odd. If the pairs of labels repeat periodically and h_j tends to infinity, the average log growth is the mean of the repeated nominal block and is nonzero. Negative mean contradicts V≥3. Positive mean bounds limsup h_j/j by that mean divided by log 2. This excludes some schedules on a fixed genuine orbit, not all escaping orbits.

[Exact replay](verify_phase_halving_budget.py): integer identities for the two-step update and the even-numerator assertion.
