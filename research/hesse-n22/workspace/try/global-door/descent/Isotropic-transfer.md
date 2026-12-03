# Consequences of the sharp qutrit isotropic selection inequality

Assume the sharp theorem in this directory's parent: for every tight weighted qutrit ray frame, some triple has Gram square-root trace s at least s₀=√[3(1+2t₃)]. The qutrit threshold is t₃=(1+4 cos(π/9))/6. The following consequences concern selected witness classes.

## Rank-one positive equal-norm witnesses

For W_i=P_i normalized rank-one projectors, the depolarized POVM support is (1−v)+v h_POVM(P) in dimension three. First suppose their rays span the full space. Choose an optimal Helstrom majorant Y≥P_i and refine a maximizing POVM into positive ray effects c_j R_j. Complementarity gives Yφ_j=P_i φ_j on R_j=φ_jφ_j*. Since P_i²=P_i, this implies tr[(Y²−Y)R_j]=0, and Parseval gives tr(Y²−Y)=0. When the R_j span all Hermitians, or when Y²−Y vanishes for any other reason, Y is an invertible projection and hence I. Then R_j=P_i and the frame is scalable, so the sharp isotropic selection inequality gives the required score 1+2t₃. Otherwise the contact projectors belong to the single traceless-Hermitian hyperplane with normal Y²−Y≠0. Positive weight elimination retaining Σ c_j R_j=I leaves at most eight positive rays. Retaining only their labels preserves the POVM optimum and can only reduce the projective maximum. Any remaining full-span counterexample to the equal-norm rank-one inequality can therefore be witnessed by at most eight active labels.

If the rays span a plane, the POVM support for the input witness equals the qubit support by compression. The established qubit theorem at w₂=√(2/3) gives at least 1−w₂+w₂ h_POVM(P) on a qubit projective strategy; extending it by the orthogonal column preserves this score. As h_POVM(P)≥1 and w₂>t₃, this suffices. A one-dimensional span is immediate. This argument gives neither a proof nor a counterexample on the nonzero-hyperplane eight-label class.

## A 3+1 lift for common-offset witnesses

Embed any qutrit POVM of rays c_i P_i as the first block of a ququart POVM and add a sharp flag F. Let W_i=P_i+bI+gF with W_f=0, where b and g are arbitrary common reals. Define
\[
 a(s)=(s-\sqrt{(9-s^2)/2})/3,\quad u=(s_0-a(s_0))/(3-a(s_0)),\qquad v=(4u^2-1)/3.
\]
These witnesses all pass the projective score test at this v, which is strictly between 0.76615450 and 0.76615453.

Take the triple guaranteed by the qutrit selection theorem, let its ray matrix have singular values h≥m≥d≥0, and put s=h+m+d. Their squared sum is 3. At fixed s and minimum d, the squared sum is at most (s−2d)²+2d² by convexity of the square. Since d≤s/3, inversion gives d≤a(s). In the triple's polar orthonormal basis tilt the left least-singular direction into the flag with cosine u, completing by one flag-assigned column. The three intended overlap amplitudes are the diagonals of R diag(h,m,u d) R*, with R the right singular-vector matrix. They are nonnegative and sum to s−(1−u)d. The total intended score is therefore at least [s−(1−u)d]²/3. The function s−(1−u)a(s) is concave on [s₀,3]. Its endpoint values are 3u at s₀ and 2+u≥3u at 3. This proves total score at least 3u².

The total useful trace is exactly three for the three useful columns, and their total flag mass is exactly 1−u². These quantities coincide with those of the depolarized input at v. Its intended score is exactly 3(1+3v)/4=3u². Thus every b,g cancels in the comparison. This does not construct a simulator for every label effect. General witnesses can assign different potentials or different matrix directions to each label.

If all **four-dimensional** contact costs instead have identical traces and are isotropic on each ray complement of a 3+1 tight frame, take the flag itself and a qutrit basis from the selection theorem. Their four fidelities sum to at least 1+(1+2t₃), giving contact visibility (1+2t₃)/3>0.862.

## Quantitative gate for an almost tight rank-one witness

For full-span rank-one positive witnesses with nonscalar Helstrom operator Y, choose the reduced contact of at most eight rays as above. A contact with at most four active rays passes by the archived 0.82 corank-one qutrit theorem after padding zeros if needed. Hence only five through eight active rays remain.

In that range the moment defect δ is at least (9/16)(1/8−1/9)=1/128: the nonnegative off-diagonal expectation of (x−1/4)² equals δ+1/16−(9/16)Σ(c_i/3)². Furthermore with unit representatives ψ_i of the witness ray, complementarity gives |⟨ψ_i,φ_j⟩|²=φ_j*Yφ_j. Since φ_j*Y²φ_j=φ_j*Yφ_j, each contact projector R_j differs from its witness projector in operator norm by ||(I−Y)φ_j||, bounded by √(3−tr Y) via the Frobenius norm. The sharpened moment theorem on the reduced contact frame supplies score at least L+1/1536. Evaluating the same labeled basis on the original witness loses at most 3√(3−tr Y). In particular 3−tr Y≤1/4608² suffices to retain score at least L, which dominates the target (1−t₃)+t₃ tr Y since tr Y≤3.
