# A frequency requirement for escaping neutral tails

**Pomirleanu Vlad-Andrei · 2 December 2026**

In the neutral-phase model let A,B,C,D be the four phases in the [phase classification](neutral-phase-matrices.md). The [three-phase invariant polygon](three-neutral-phases.md) defines a positive homogeneous gauge J(x,y)=max(x/395,y/225,(2x+5y)/1215,(4x+7y)/2133). State visits may be grouped as isolated B,C,D or as a predecessor X in {B,C,D} followed by a maximal run A^(2r). This uses the previous mod-3 table, after excluding a finite initial segment; an infinite pure A run is already impossible by the fixed-word determinant argument. In the chronological notation X A^(2r) the product is A^(2r) X. These groups are disjoint, as a predecessor is never A. Arbitrary single B,C,D are nonexpansive.

A has eigenvalues 1 and -1/10 with spectral projector P=[[2,3],[6,9]]/11 onto eigenvalue 1. Hence A^(2r)=P+100^(-r)(I−P); for r≥1 it is a convex combination of A² and P. Positive matrices attain the maximum J on the polygon at one of its three upper vertices (395,79),(360,99),(45,225). For the six endpoint matrices A²X and PX, exact integer ratios give the following bounds, sharp over the closure of r:
 B A^(2r): 1921/1485 ; C A^(2r): 1477/1500 ; D A^(2r): 17459/13365.
Every genuinely realized indefinitely neutral escaping tail therefore has infinitely many A runs preceded by B or D. More quantitatively, if g,b,d count completed runs preceded by C,B,D, respectively, then
 J(final)/J(start) ≤ (1477/1500)^g (1921/1485)^b (17459/13365)^d.
At successive group endpoints a genuinely noncycling orbit tends to infinity: any bounded integer state region has finitely many possible ordered pairs, and a repetition cycles. Therefore the weighted sum of logs on the right must tend to +infinity. Among A runs, the liminf of the fraction preceded by B or D is at least log(1500/1477)/log((1500/1477)(17459/13365)), about 5.47%. Any eventually neutral tail falling below that lower frequency bound (at the liminf) cycles. This is a deterministic constraint rather than an arithmetic rule forcing the density to be lower; it does not close even the all-neutral case without further work.

Separate exact mod-5 filter when no D occurs: between consecutive 5-dividing phases A/B, if the intervening phase word is exactly C^k, A C^k A is forbidden for k=3 mod4 and A C^k B for k=1 mod4. B C^k A and B C^k B have no obstruction at this test. This is the rank-one product test: C is diag(3,1) modulo five, A has column (1,1) and row (1,3), B has column (0,1) and row (2,4). The intervening form must be nonzero modulo five in a genuine coprime path. In particular CA² routing and AC routing must not be interchanged.

[Exact replay](verify_neutral_run_predecessors.js).
