# Physics #15: exact block-preserving threshold for flagged Hesse

## Status and scope

The full minimax question remains unresolved in this note. The original conjecture of Cobucci et al. asks whether the flagged Hesse measurement has the lowest depolarizing visibility among all POVMs on four levels. Its reported unrestricted visibility is about 0.78233002. Here we prove the exact visibility for the flagged Hesse measurement under a strict restriction on the *simulator*: every underlying projective measurement must commute with the one-dimensional flag projector. This restricted threshold is about 0.75802037. We also give an exact three-coordinate reduction for the unrestricted benchmark (not a universal extremality proof).

Source: G. Cobucci et al., https://arxiv.org/abs/2508.03652, Eq. (9), Appendix C and Appendix E.2.

## Restricted simulator

In the qutrit block let P₁,…,P₉ denote the normalized Hesse rank-one projectors. The ideal POVM is E_i=P_i/3 on that block for i≤9 and E_f=|f⟩⟨f| in the flag block. Use the paper's depolarization E_a(v)=vE_a+(1−v) tr(E_a) I₄/4. Its qutrit part has E_i(v)=v P_i/3+(1−v)I₃/12 and E_f(v)=(1−v)I₃/4. The scalar flag side can be handled independently by choosing its reported label with exactly the desired probabilities. A block-preserving simulator thus exists exactly when the qutrit part (including the erasure outcome f) is a mixture of labeled qutrit projective measurements: combine each qutrit basis with the orthogonal flag projector and independently label the latter. Classical postprocessing may be made deterministic on each seed by splitting the random choice.

For a labeled qutrit orthonormal basis, let k be the number of basis vectors labeled by any of the nine SIC outcomes, and T the sum of their overlaps squared with their intended projectors P_i. The maximum score for each integer k is
    g(0)=0,
    g(1)=1,
    g(2)=1+√3/2,
    g(3)=(4/3)(1+cos(π/9)).
For k=2 repeated labels give score ≤1. For distinct i,j, the two-vector problem is equivalent to optimally discriminating the two unit states: if Q₂ is orthogonal to Q₁ then tr(P_j Q₂)≤1−tr(P_j Q₁), with equality by taking Q₂ along the complementary projection of the j-state. The optimal score is 1+λ_max(P_i−P_j)=1+√(1−|⟨i|j⟩|²)=1+√3/2. The last value uses the published Hesse witness bound in Appendix C, Table I, multiplied by 3, with attainment from the qutrit simulation in Appendix D. The published attained witness value for a mixture implies some projective seed attains it because the witness is linear in the mixture.

The successive slopes of the four points are strictly decreasing: 1, √3/2, g(3)−g(2). Thus the upper score at an expected SIC-label count k̄∈[2,3] is g(3)−(3−k̄)(g(3)−g(2)), realized by mixing the optimizing two-label and three-label bases. Along the target line k̄=Σ_i tr E_i(v)=(9+3v)/4, T=(3+9v)/4.

To prove the score bound suffices at the target boundary, twirl the attaining mixture by the qutrit Hesse symmetry group with corresponding label permutations. Its nine effects are determined by their total trace and score, because the group is transitive on the SIC rays and each stabilizer has scalar commutant on the perpendicular complement. Here is a concrete check of the latter fact for P onto (0,1,−1)/√2. Both diag(ω,1,1) and the 3×3 Fourier unitary fix P and preserve the Hesse rays (the Fourier normalizes the Weyl group and fixes the seed up to phase). Commuting with the diagonal separates |0⟩ from the last two coordinates. The stabilizer also includes their swap, separating the symmetric and antisymmetric lines. On the complementary two-dimensional span of |0⟩ and (0,1,1)/√2 the Fourier mixes the two distinct diagonal eigenspaces, forcing equal scalars there. The flag label is invariant and its qutrit block is scalar, since it commutes with the shift and phase Weyl operators. Therefore the twirled effects are exactly the target at its boundary, and smaller visibilities follow by mixing with the trivially simulable v=0 measurement.

Write d=g(3)−g(2). Solving the score inequality along the target line gives the exact restricted threshold
    v_block = (4g(3)−3−3d)/(9−3d) = 0.7580203671381945…
This is below the unrestricted benchmark reported by the authors. Merely mixing qutrit bases with an untouched flag cannot reproduce the more accurate known four-dimensional simulation.

## Unrestricted flagged benchmark: exact three-coordinate reduction

Twirl a four-dimensional labeled PVM by the same qutrit group extended trivially on the flag, and by the sign flip of the flag (to kill all off-block terms). A twirled tuple is uniquely specified by
    S=Σ_i Tr(P_q F_i),  T=Σ_i Tr(P_i F_i),  L=Σ_i ⟨f|F_i|f⟩   (i over SIC labels),
where P_q projects onto the qutrit. Indeed, transitivity and the stabilizer proof above give each SIC effect the form aP_i+b(P_q−P_i)+c|f⟩⟨f|, and F_f is its complement across the sum. This is a linear one-to-one correspondence on the invariant tuples. The reachable triples are precisely the convex hull of the triples of labeled four-dimensional orthonormal bases, because twirling is an average of allowed simulations and the target is invariant. Carathéodory's theorem in R³ gives a representation by at most four such **twirled seeds**, whenever the target is simulable. The target line is
    (S,T,L)=((9+3v)/4,(3+9v)/4,3(1−v)/4).
This reduction requires no SDP relaxation. It describes how to certify the Hesse benchmark with a low-dimensional convex hull, but does not compare non-Hesse measurements with it. Proving a universal lower visibility bound at the flagged-Hesse value or finding and certifying a better ququart POVM remains the decisive next task.
