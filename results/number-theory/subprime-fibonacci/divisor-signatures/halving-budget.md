# A same-seed bound on long halving gaps

**Pomirleanu Vlad-Andrei · 2 December 2026**

> **Applicability note.** Genuine long halving gaps are separated by two consecutive nonhalving steps. The individual-step identity below remains valid, but the illustrative schedule with a positive gap before every individual nonhalving step is excluded already by parity. See the [complete phase bound](phase-halving-budget.md) for the applicable orbit statement.

In a positive coprime subprime Fibonacci orbit, let d_j be the successive nonhalving labels (1 for an undivided prime and an odd prime for a composite). Let h_j≥1 be the number of divisor-2 steps immediately before d_j, on the part of the itinerary being considered. With V=a+2b and z=b−a, a halving preserves V and sends z to −z/2. For any other label d, the update sends V to b+2(a+b)/d; since b=(V+z)/3 and a+b=(2V−z)/3, this gives
`V_new/V = (d+4)/(3d) + ((d−2)/(3d)) z/V`.
Set ρ(d)=(d+4)/(3d). Positivity at the start of the preceding gap implies |z|/V<2^(−h_j) after its halving steps. Therefore the logarithmic change at d_j differs from log ρ(d_j) by at most 2·2^(−h_j): the relative error is at most 2^(−h_j) and |log(1+x)|≤2|x| for |x|≤1/2.

A genuine positive primitive state with a=b is (1,1) and has a prime sum, so it cannot start a halving gap. The integer difference at the start of a gap is nonzero and is divisible by 2^h_j. Hence V before it is strictly larger than 2^h_j. Combining with the previous log estimate gives
`h_j log 2 < log V_seed + ∑_(i<j) log ρ(d_i) + 2 ∑_(i<j) 2^(−h_i)`.
In particular, when the final series is finite and h_j log 2 minus the sum of earlier log multipliers is unbounded, no fixed positive coprime genuine seed can realize the itinerary. For illustration, h_j≥j with d_j alternating between 1 and 5 is impossible because ρ(1)ρ(5)=1. This illustrative itinerary is not asserted to pass the other arithmetic constraints. The result addresses a class of long-gap schedules, not eventual cycling for all seeds.

[Exact supporting replay](verify_halving_budget.py) checks the integer identity and the multiplicative constant for the example.
