# Every pure ququart contact cost passes at 83/100

Assume A_i=s_i Q_i in four dimensions with arbitrary positive traces, rank-one Q_i, and a contact POVM. We prove visibility **at least 0.83**, strictly above flagged Hesse. The proof uses only three cost rays at a time.

## Spectral necessary condition for failure

For three labels put τ=(Q_i+Q_j+Q_k)/3 with decreasing nonzero spectrum padded to length three. Write d(τ)=[√λ₁−√λ₂−√λ₃]_+. The proof for three costs in Pure-pole.md gives normalized projective cost at most d(τ)² (normalization is three times cost divided by assigned trace). Indeed the upper bound in an eigenbasis of the dual was [√p−√q−√r]² with √p≥√q+√r in the positive-cost case. Now λ₁≥p and tr√τ≤√p+√q+√r by concavity under pinching. These imply the eigenvalue version. Choose a three-space containing the selected rays, then assign its orthogonal line to the selected label of greatest trace. This has zero additional cost and increases the denominator by at least one third of the three-space denominator. Hence the four-dimensional normalized cost is at most the same value.

Let v=83/100, and suppose every projective strategy fails at v. Every triple has d(τ)>√(1−v), allowing repetitions. Expanding the square root gives the exact identity

    (1−d(τ)²)²/4 = e₂(τ)+2 d(τ)√e₃(τ).

Consequently every triple must satisfy

    e₂(τ)+2√(1−v)√e₃(τ)< v²/4.

With D its ordinary ray Gram determinant, e₃(τ)=D/27. Maclaurin's inequality e₂(τ)≥3 e₃(τ)^(2/3)=D^(2/3)/3 forces D<9/50 by the last inequality, checked at D=9/50. Thus √D≥D/√(9/50).

## Contact selects a favorable triple

Let ρ minimize purity t in the convex hull of all Q_i, decomposed on its active face with probabilities p_i. Then tr(ρQ_i)≥t for all labels with equality on the active set. If ρ=I/4, unconditional triples have E e₂(τ)=(1−t)/3=1/4, already ruling out failure. Otherwise the active hyperplane is proper in the fifteen-dimensional trace-one space and at most fifteen active labels suffice.

For t>1/2 and t<1, B=ρ−tI has inertia (+,−,−,−). Indeed the top eigenvalue of ρ exceeds its purity except for the uniform-on-support case, and t>1/2 leaves the other eigenvalues strictly smaller. A pure singleton hull violates the contact condition. Cone Cauchy–Schwarz shows B⁻¹ is nonpositive on every cost complement since tr(ρQ_i)≥t, as in the qutrit proof. Summing over the original physical contact gives tr B⁻¹≤0. Now det B<0, so e₃(B)≥0. Expanding and substituting e₂(ρ)=(1−t)/2 yields

    e₃(ρ) ≥ t(2t−1)².

For three independent draws E D=6e₃(ρ) by the exterior-power trace (equivalently Cauchy–Binet). Under failure, therefore, E√e₃(τ)≥6e₃(ρ)/√(27·9/50). If t≥3/5, the unconditional lower bound
     
    (1−t)/3 + [4√(1−v)/√(3·9/50)] t(2t−1)²

already exceeds v²/4 throughout [3/5,1].

For t≤3/5 try a binary strategy first. Embedding the binary pair from the qutrit proof and assigning every spare column to the greater trace gives visibility at least √d_ij where d_ij=1−tr(Q_iQ_j). Failure gives d_ij<v² and p_i≤1−(1−t)/v²<13/30. Pad the probabilities to m=15 entries and set a=Σp_i²,b=Σp_i³. Then (m+2)a−2m b≥1 because the difference from 1 equals Σ(p_i−1/m)²[m−2−2m p_i]. Conditional on distinct draws, the mean e₂(τ) is thus at least (1−t)m/[3(m−1)] by the row-sum argument in Pure-pole.md. The probability of distinct labels is at most (14·13)/15² by Maclaurin. All repeated-label determinants vanish, so the e₃ lower estimate gains a factor at least 225/182 on these conditional draws.

For t≤1/2 the conditional e₂ bound alone exceeds v²/4. For 1/2≤t≤3/5 the exact cubic lower bound

    (15/14)(1−t)/3 + (225/182)[4√(1−v)/√(3·9/50)] t(2t−1)²

exceeds v²/4 throughout. The verifier rounds the bracket down to 2.24 and checks all cubic Bernstein coefficients on rational subintervals. This contradicts the assumed failure and proves the theorem. The same rank-one result holds for phase- and trace-unequal tuples.

For general positive contact costs, if each lesser eigenvalue is ≤ε s_i, then A_i≤s_i (Q_i+ε I). Taking advantage of the vanishing kernel and the fact the largest eigenvalue fraction is at most 1−λ₂/s_i gives A_i≤s_i[(1−2ε_i)Q_i+ε_i I] for ε_i=λ₂(A_i)/s_i (second largest eigenvalue). Thus passing the pure bound at u with modified traces yields visibility ≥u−(2+2u)ε in d=4. For ε≤.013 this exceeds the flagged Hesse threshold.
