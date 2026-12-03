# Universal bounds and a global phase-family theorem

The universal constructions apply to arbitrary finite POVMs by spectral refinement and subsequent coarse-graining. Write E_i=t_i P_i for a rank-one refinement in dimension N, so Σt_i=N and Σt_i P_i=I. The qubit input is the established universal qubit projective visibility √(2/3) (Hirsch et al., https://arxiv.org/abs/1609.06114). All new scalar bounds are enclosed by verify_split.py without third-party dependencies.

## A line chosen at an angle, followed by a pair correction

Take index i with probability t_i/N. Choose a unit vector on its line and form a random ray R at squared overlap s, by using amplitude √s on that vector and amplitude √(1−s) times a uniform complex unit vector in its complement. Measure R, reporting i there; on I−R simulate the compressed POVM at the dimension-(N−1) universal visibility w. Different choices of basis on the complement give ordinary randomized full bases after adjoining R.

Put
[
 \alpha=(Ns-1)/(N-1),\quad
 k=((N+1)(N+2)s^2-4(N+1)s+2)/(N(N-1)),\quad c=w+(1-w)/(N-1).
]
The conditional first moment is αP_i+(1−α)I/N. Write T(X)=Σt_i P_i X P_i. The unnormalized averaged second-moment map for R equals
[
 T'(X)=kT(X)+(1-k)(X+\operatorname{tr}(X)I)/(N+1).
]
Indeed with Q=I−P_i, the conditional tensor moment is I+swap times the sum of (s²/2)P_i⊗P_i, s(1−s)(P_i⊗Q+Q⊗P_i)/(N−1), and (1−s)² Q⊗Q/[N(N−1)]. This follows by phase averaging and the second Haar moment on the complement. Expanding Q, the P_i⊗P_i term has coefficient k after multiplication by I+swap. The terms linear in P_i sum to scalars times identity by frame normalization, leaving the stated isotropic contribution (its coefficient follows by trace). This calculation uses a POVM-dependent sampler even when its marginal second moment happens to be isotropic.

For label a the simulated effect has trace t_a. Up to a scalar multiple of t_a I its two terms are
[
  [\alpha+(N-2)w+c(1-k)/(N+1)]E_a/N + ck T(E_a)/N .
]
This follows by expanding (I−R)E_a(I−R) and tr((I−R)E_a)(I−R). For example k=0 at s=(2+√(2N/(N+1)))/(N+2), which alone takes the qutrit bound past 0.50.

For stronger bounds take k≥0 and 0≤g≤1/2. For each unordered pair i,j put x=tr(P_iP_j), f=x−g². Add an unnormalized binary strategy with weight 2ck t_i t_j |f|√(1−x)/N. Its two effects are (I ± sign(f)(P_i−P_j)/√(1−x))/2, assigning plus to i. Skip zero weights. This is valid by the two-ray spectrum, and is simulated in the eigenbasis. The traceless contribution to label a is
[
 (ck t_a/N)\big[(1-Ng^2)P_a-T(P_a)+g^2 I\big].
]
It cancels the frame-dependent term exactly. The scalar budget consumed at a is at most ck t_a m/N, where m=1−2g+Ng². To see this, on [0,1],
[
 |x-g^2|\sqrt{1-x}\le g^2+(1-2g)x .
]
For x≤g² it follows from |x−g²|≤g². For x≥g² the left side is concave and the right side is its tangent at x=2g−g² (endpoints by continuity). Sum with weights t_j using Σ t_j x=1. Add deterministic labels to fill every unused scalar budget. The total added strategy has mass ck m, so after division by 1+ck m the result is normalized and has trace t_a at each label. The exact visibility is
[
 V_N(w;s,g)=
 \frac{\alpha+(N-2)w+c(1-k)/(N+1)+ck(1-Ng^2)}{N(1+ck m)}.
]
The continuous randomization can be replaced existentially by a finite convex mixture since the labeled simulation set is the convex hull of a compact set in finite dimension.

Set w₃=V₃(√(2/3);878/1000,205/1000) and w₄=V₄(w₃;91/100,162/1000). These are exact algebraic lower bounds, with 0.53196587<w₃<0.53196588 and 0.43726518<w₄<0.43726520. There is a precise obstruction to reaching 0.45 merely by tuning these parameters with this uniform pair-cost bound. Subtract T times the positive denominator from the numerator for a trial upper limit T. The coefficient multiplying ck is at most N/(N+1)−NT+NT²/(1+NT), by maximizing the quadratic over g. The remaining quadratic in s has negative leading coefficient and negative discriminant at (N,T)=(3,0.534) for the qubit input and (4,0.44) for all 0≤w≤0.534 (affine dependence before testing negativity, so test both endpoints). The verifier checks these statements by interval arithmetic. A better pair-packing cost or a different simulator could improve this bound.

## The entire phased WH SIC family

In dimension three put h(t)=(0,1,−exp(it))/√2. Take its nine Weyl translates, with effects X^x Z^z |h(t)><h(t)| Z^(−z) X^(−x)/3 and the fixed indexing x+3z. For every real t the flagged version is simulable at the exact four-dimensional Hesse threshold v_*. The unflagged version is simulable at t₃=(1+4cos(π/9))/6. The statements are global in the phase t, include all common unitaries and outcome permutations, and extend to convex mixtures by linearity. Here is the construction.

Start from the same 72 independent triples and their Milestone 1 bases. For the unflagged case take the ordinary polar columns A(A*A)^(-1/2), which is the same qutrit formula with shrink parameter u replaced by 1. At t=0 the Clifford twirl gives the target: by transitivity and the two-dimensional scalar stabilizer block it is determined by the total overlap (h+m+d)²/3=1+2t₃, where h,m,d are the three singular values from Milestone 1. For completeness this qutrit visibility is sharp at t=0. Use W_i=P_i, whose noisy score is 1+2t₃. If the three labeled rays span at most two dimensions, the projective score is at most two by comparison to their common span projector. Otherwise the exact polar bound is max over simplex weights p of (tr sqrt(Σp_i P_i))². At the uniform weights the three derivatives of the unsquared concave function coincide by the constant diagonals of the triple Gram spectral projectors. The resulting ceiling is (h+m+d)²/3, attained by the polar seed. This also covers randomized labels by refinement. For the trigonometric identity let S=h+m+d. Their symmetric functions yield S³−6S=2√6 (square hm+hd+md using h²+m²+d²=3, h²m²+h²d²+m²d²=9/4 and hmd=√(3/8)). Hence C=(S²−4)/4 satisfies 8C³−6C−1=0, and C in (0.93,0.95) selects cos(π/9). In the flagged case retain the Milestone 1 u and both flag signs. The seeds give precisely D_v*(H) at phase zero, with the flag label treated by normalization.

For a label with row type x, the only desired qutrit coherence is at cyclic position (x+1,x+2) modulo three. Changing the fiducial phase multiplies this entry by exp(−it), leaving every diagonal entry unchanged. In all constructions below unwanted coherences can be removed without changing these entries: average conjugations by diag(ω^a,ω^b,ω^c), ω³=1, with a row-dependent permutation of z chosen to undo the induced root-of-unity phase on the intended entry. First average over Weyl with matched labels to impose covariance. For a fixed label the diagonal subgroup fixing its phase independently rotates the missing coordinate, killing its unwanted coherences. Flag sign kills cross blocks. These averages preserve correctly covariant diagonals and intended entries.

Of the 72 triples, 54 use just two row types. For each such seed, apply a single diagonal unitary whose two specified cyclic phase differences are both −t. There are only two equations and their third cyclic difference is free. Every SIC column present in the seed now has its intended effect entry rotated by −t with exactly the old diagonals. This rule is applied to the seed's whole basis.

The other 18 triples use all three row types. Divide them into two sectors by Σz modulo 3, with nine triples in each. Weyl translations preserve each sector and act transitively on labels. Complex conjugation exchanges sectors and preserves label zero. Thus their individually averaged effects have identical diagonals, and conjugate intended entries at label zero. Use a common real normalization equal to the conditional average per appearance of that label. Denote the two entries by −A±iB with B≥0. The verifier constructs the three contributing columns for one sector using interval spectral projectors. It certifies A>0 and 1/5<B/A<1/2 both for u and for 1. The sector masses and per-label appearance frequencies match, so the original average entry is −A.

Each sector can also undergo a rotation of its intended entries by 2π/9 with no change in diagonals. Indeed choose a diagonal qutrit unitary whose three cyclic phase differences equal 2π/9 modulo 2π/3. Such differences can sum to zero modulo 2π, and independent cyclic shifts of z in each row undo the multiples of 2π/3. Weyl covariance keeps diagonal entries identical across z in a row. Thus the convex hull of attainable entries includes the polygon with vertices exp(2πik/9)(−A±iB), 0≤k<9, all with exactly the same labeled diagonal data.

That polygon contains the disk of radius A. Write θ=atan(B/A), so π/18<θ<π/6. The angular gaps between vertices are at most 2θ: for θ≤π/9 the gaps are 2θ and 2π/9−2θ, and for larger θ even a single nine-vertex orbit has gaps ≤2θ. All vertices have radius A/cos θ. Their supporting chords therefore lie at distance ≥A from zero. In particular −A exp(−it) is available with the original diagonal data. Mix the two-row and three-row strategies in their original proportions. Their diagonals are unchanged and their entire intended coherence has acquired the required phase. Covariance and normalization complete the labeled simulation.

This covers the displayed one-parameter WH SIC family. A general pure WH fiducial can have three nonzero computational amplitudes and three distinct coherences. The two-row phase adjustment, and the single complex disk controlling the other seeds, then give no simultaneous inclusion for that set of coherences and diagonals.

## A further region of WH fiducials with population bounds

Let ρ be any WH qutrit seed, including a mixed state. In any eigenbasis of a nontrivial Weyl operator let p_min,p_max be its smallest and largest diagonal entries. Every WH seed with equal populations is simulable at visibility one: for a pure equal-modulus seed, the three phase translates are an orthonormal basis; for a mixed equal-diagonal seed, the three translated density matrices form a trace-one three-outcome qutrit POVM and are projectively simulable. An elementary proof of the mixed case is to normalize the seed to a three-by-three complex correlation matrix. An extreme point of rank r requires the three diagonal constraints to span Herm(r), or a small signed perturbation on its support preserves its diagonal. Hence r²≤3, forcing rank one. The flat-diagonal slice is the convex hull of its pure flat-diagonal states. Clifford conjugation gives the assertion for every Weyl eigenbasis.

Write Δρ for the diagonal of ρ. At visibility w, split the depolarized seed as a mixture of a diagonal state and a flat-diagonal state. The former gets weight z=w(1−3p_min), with unnormalized matrix zI/3+w(Δρ−I/3). The remainder is (1−z)I/3+w(ρ−Δρ). Both are positive if
[
 w[1-3p_{\min}-3\lambda_{\min}(\rho-\Delta\rho)]\le1.
]
The criterion includes endpoints by continuity. Since λ_min(ρ−Δρ)≥−p_max, the simple sufficient bound is w≤1/[1+3(p_max−p_min)]. Diagonal seeds simulate by classical processing of the eigenbasis. This proves qutrit Hesse-level coverage on a full-dimensional region, including all pure seeds with population spread at most (1/t₃−1)/3 in any Weyl eigenbasis. For the flagged problem use w=4v_*/(3+v_*): in the qutrit block reserve flag probability (1−v_*)/4, and in the flag line use the target classical distribution. This proves flagged coverage whenever that spread is at most (1−v_*)/(4v_*). None of these criteria assumes a finite sampling of fiducials.
