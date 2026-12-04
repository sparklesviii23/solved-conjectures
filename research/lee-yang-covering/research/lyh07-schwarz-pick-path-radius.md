# Weighted-path Harnack bound and rooted first-zero certificate

**Scope.** Finite connected loopless ferromagnetic Ising graphs X with strictly positive finite couplings J_e. Uniform imaginary field is t; t_X is its first positive Lee–Yang zero. Port fields may otherwise be on the entire real torus in the comparison of moduli. Source input: the strict multivariate Lee–Yang disk theorem, e.g. [Watanabe §2 and Lemma 3.4](https://arxiv.org/html/2612.02542v1). This gives a sufficient criterion for a cover comparison, not the general conjecture.

## 1. Pin-to-pin contraction

For distinct x,y let tau_xy be the maximum, over simple x–y paths, of the edge product of tanh J_e. Let tau_xx=1. In activity coordinates z_j (plus-spin vertex contributes z_j, minus contributes 1), fix x minus, and let f be the quotient of the y-plus and y-minus partition sums, omitting y's own activity. Then, for |z_j|≤1 at every other vertex,
    |f|≤(1−tau_xy)/(1+tau_xy).
The denominator has no zero in this polydisk: it is the activity partition function at z_x=z_y=0, up to a nonzero constant, so the connected strict disk theorem applies.

**Proof.** Fix any simple path and induct on its length in the current graph. Freezing x minus deletes x, multiplying each neighbor's activity coordinate by exp(−2J_xj) (with J_xj the sum of any parallel couplings). The same factor multiplies f if the neighbor is y. Only the component containing y is needed after deletion: any common factors cancel. On the open polydisk this cancellation is literal; take radial limits to the boundary, or use the pinned denominator bound above. For a one-edge path, the quotient on the remaining graph, with y free, has modulus ≤1 by Lee–Yang: otherwise taking z_y=−1/f strictly inside the disk would produce a zero. This also handles a one-vertex component. The factor at y gives |f|≤exp(−2J_xy).

For a longer path let z be the next vertex; after deletion, its activity is attenuated to modulus at most a=exp(−2J_xz). If x also neighbors y, its factor can be dropped for an upper bound. Leave all other activities at their attenuated values and consider the y quotient g as a holomorphic function of the activity at z in the y component. By Lee–Yang it maps the open disk into the closed disk. By induction |g(0)|≤r, where (1−r)/(1+r) is the product along the remaining path from z to y; the induction includes arbitrary moduli ≤1 at other vertices. Schwarz–Pick and the disk triangle inequality give |g(w)|≤(r+a)/(1+ra) for |w|≤a. The Cayley map k(r)=(1−r)/(1+r) changes this composition to k(r)k(a), proving the full path bound. Supremizing over paths proves the claim. Constant disk maps are covered by continuity or the maximum-modulus principle. No monotonicity of complex phases is assumed.

## 2. Hessian Harnack inequality and radius

Set M_x=−i〈σ_x〉 and S_xy=〈σ_x σ_y〉−〈σ_x〉〈σ_y〉. At real angles with nonzero partition function, write paired pinned amplitudes as A exp(±iα) and B exp(±iβ), where A corresponds to matching two spins and B to opposite spins. Spin flip conjugates the partners, and B/A=|f|. In case B=0 choose β arbitrarily. Put D=A cosα+B cosβ. Then S_xy=(A²−B²)/D², and 1+M_x²=|A exp(iα)+B exp(iβ)|²/D² (reverse β for y). Therefore
    S_xy≥tau_xy max(1+M_x²,1+M_y²).
For a uniform field t<t_X, differentiating gives
    d arctan M_x(t)/dt=Σ_y S_xy(t)/(1+M_x(t)²) ≥ D_x := Σ_y tau_xy.
Since arctan M_x(0)=0 and its continuous principal branch stays below π/2 before the first zero,
    t_X≤π/(2 max_x D_x).
No asymptotic claim or pole expansion is needed. A cover H→G of girth or monodromy arbitrary therefore satisfies t_H<t_G if max_x D_x(H)>π/(2t_G); replace > by ≥ for weak comparison. At any vertex x above a, D_x(H)>D_a(G) whenever H is connected and has >1 sheet: lift one maximizing path to each base vertex, and include positive weights from all unused vertices in H. This does not close the conjecture, since both radius estimates are upper bounds. For example, on a single bond J with τ=tanh J, the true t_G=arctan(τ^(−1/2)) and for τ=1/3 this is π/3, strictly below π/(2(1+τ))=3π/8.

## 3. Sharper spectral rates

In the spectral-density certificate [internal companion: lyg06-spectral-density-Schreier.md], the only input to its Rayleigh bump is a bound on Σ_y θ^dist(x,y) for θ≤min_e tanh J_e. Section 2 gives the stronger C=π/(2T) if t_X≥T. Replace every C=csc²T in the finite count's radius, Rayleigh gap, and cutoff with π/(2T). Keeping its definitions P=A/d, b=2√θ/(1+θ), and ν=(b−√θ)²/b, at λ₂(P)≤b one gets log N=O(C log(C+1)) and hence t_X=O_{d,θ}(loglog N/log N).

If λ₂(P)≤L<b, pick θ'<θ with b'=2√θ'/(1+θ')>L and κ²=(b'−L)/(1−L). For V_d(R)≤κ² N/4 the same f(v)=(θ')^(dist/2) test gives κ/2≤(θ'/θ)^(R/2)√(π/(2t_X)), so t_X≤(2π/κ²)(θ'/θ)^R. This doubles the exponent to α=log(θ/θ')/log(d−1). In cubic Ramanujan graphs at J=log 2 (θ=3/5, take θ' approaching 1/2 from above) α can approach log(6/5)/log 2≈0.263034. For large varying n-vertex bases and N≥n^4, choose α>1/4; since t_G≥π/(2n), t_H/t_G→0. This needs the stated spectral hypothesis, not a result for all covers. No priority claim.
