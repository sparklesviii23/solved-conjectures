# Five-outcome qutrits — partial global certificate

The arbitrary-rank theorem at the Hesse value is **open**. Two different sets remain. The sorted six-coordinate polygon describes rank-one frames. There are also five-label extremal POVMs of ranks (2,1,1,1,1) which it omits. A finite certificate for the latter cannot be inferred by merging a convex combination of rank-one five-label frames.

In this note v=79313/100000 exceeds t₃, u=74377460209/110940450000 is the unrestricted qutrit visibility, and b=.82 is the previously certified four-label **rank-one** visibility. Run `python3 -IS /absolute/path/to/verify_five_global.pyz`. It replays the needed prior estimates, the new rational inequalities, the interior-cell certificate and the residual volume calculation. Its final status is OPEN. No previous milestone file was edited.

## The omitted extremals

Before normalization take A₀=diag(1,1,0) and four outer products of e₃, e₁+e₃, ie₁+e₃, e₂+e₃. Their sum S is positive definite since it dominates I. The five effects S⁻¹ᐟ²A_i S⁻¹ᐟ² form a POVM with the asserted ranks. On the first support take all four real dimensions of Herm(2). Together with the four remaining projectors these eight matrices are real-linearly independent. This follows directly from the real and imaginary (1,3) entries, the (2,3) entry, and then the (3,3) entry. The verifier also row reduces the supported operators. Invertible congruence transports that independence to the normalized effects. In any nontrivial convex decomposition, positivity forces differences to be supported on the original effects, and completeness forces their sum to vanish. Independence precludes such a decomposition. A stochastic relabeling expands into deterministic relabelings, so it does not restore the claimed reduction. [Extremality criterion of D’Ariano, Lo Presti and Perinotti](https://arxiv.org/abs/quant-ph/0408115)

For a five-nonzero-label extremal the sum of squared ranks is at most 9, so this is the only additional rank pattern. Its generic quotient dimension is 11: the rank-two Hermitian positive stratum contributes 8 dimensions and the four rank-one effects contribute 20. Completeness removes 9 dimensions and common conjugation removes 8 for an irreducible frame. Equivalently choose the rank-two effect T, and when I−T is invertible, normalize the remaining four rays by (I−T)⁻¹ᐟ². Their normalized four-ray frame has three shape parameters, and the rank-two effect in its fixed coordinate system has eight. The singular case is included by taking limits or working with the supported effects directly. Smaller outcome counts can also be embedded with zero labels; all arguments claiming the .82 four-label input here use four rank-one effects.

One mixed-rank region is covered. If tr T=t≤.007, simulate the normalized four-ray frame with weight λ=v/b. Use a binary spectral test to supply D_v(T) of mass at most (1+2v)t/3, distributing its failures with probabilities c_i/(3−t). After inverse D_u, the smallest eigenvalue per c_i of every remaining effect is bounded below by
     
    (1−λ)/3 − (v/u)t/(1−t) − [(1+2v)t/3+(v/u−1)t/3]/(3−t).

Indeed the normalizing congruence changes the operator by at most t c_i/(1−t), and its trace increases with nonnegative residual coefficient. All estimates use only 0≤T≤tI. The scalar bound and remaining probability budget are positive at .007.

## A rank-one small-trace cutoff of .047

Let the rare effect be tP, Q=I−P, and L=(I−tP)⁻¹ᐟ². For the other four labels put B_i=L E_i L and d_i=tr(QE_i). The B_i sum to I, while the QE_iQ sum to Q. Take λ=(v/b)(1−.856t) of the four-label simulator. Take a separate projective branch of mass mt, m=(1+2v)/3. Give P to the rare label. On the plane, send a fraction (1−v)/(1+2v) of responses to the rare label and use the rest for the depolarized qubit POVM D^(2)_(1/2)(QE_iQ). The rare effect is exactly D_v(tP). The useful plane effects contributed are vt D^(2)_(1/2)(QE_iQ). Visibility 1/2 for any qubit measurement follows by sampling a rank-one refinement with probability c_i/2, measuring along its ray, and choosing a fresh independent label on failure.

Here are the exact residual tests. Write h=tr(P E_i)/c_i, R=(1−t)⁻¹ᐟ² and choose the second axis along the projection of the useful ray onto Q. The strong and weak plane eigenvalues divided by c_i t are F=3v(1−h)/4 and f=v(1−h)/4. Set

    a = [1−v/u + λ(b/u−1)(1+h(R²−1)) + t(1/u−1)(F+f)]/3.
    A = a + (v/u−λbR²/u)h.
    J = a + (v/u−λb/u)(1−h) − tF/u.
    C = (v/u−λbR/u)√[h(1−h)].

The inverse D_u residual divided by c_i is the block [[A,C],[C,J]] and the scalar a−tf/u. This also holds at h=0,1 by continuity. After clearing denominators the checker proves A>0, a−tf/u>0 and AJ−C²>0 over h∈[0,1], R−1∈[0,.0244]. This rectangle includes every 0≤t≤.047. Each entry times R⁴ is polynomial with separate degrees at most (6,1), apart from the explicitly paired square root. The determinant times R⁸ has degrees at most (12,2). Exact Bernstein controls with subdivision and an off-grid interpolation check verify positivity. The residual sum (1−λ−mt)I has positive mass throughout. At t=0 the four-label simulator suffices directly.

## Sharp flags, including a class whose worst case is exactly the tetrahedron

Consider a sharp qutrit flag beside a four-ray qubit POVM. If each qubit effect has trace 1/2, the minimum visibility over this entire class is the flagged-tetrahedron value vₑ∈(.79845220447136,.79845220447137).

To see this, write the four unit Bloch vectors as n_i. Their sum vanishes. In a suitable coordinate system they are the four even sign variants of a single vector. Indeed the half-sums (n₁+n_j)/2, j=2,3,4, are mutually orthogonal since opposite pair sums are negatives and all four vectors have the same length. Their sum is n₁. Handle zero axes by an orthogonal completion. The even sign flips are physical qubit rotations acting transitively on the labels. Average a separating witness under these rotations with the corresponding label permutations, and under flag dephasing. Subtract the common flag witness. Each useful witness now has top block T I+u_i·σ and bottom scalar Z, with all u_i even sign variants of one vector of norm M. Their sum vanishes. The useful target score at v, divided by two, is at most (1−q)T+qZ+vM, where q=(1−v)/3.

Choose the pair of u's with largest difference 2Mh. Then h≥√(2/3) by the mean pairwise squared distance. Choose its orthogonal sum and difference Bloch axes m,l, using limiting axes for zero sums. A tilted qutrit basis with useful columns e₊/√2 ± [√(1/2−q)e₋ + √q f] and the remaining column reporting flag has score divided by two

    (1−q)T + qZ + M[√(1−2q)h + q√(1−h²)].

Here e₊,e₋ are the ± spinors of m, with relative phase chosen to produce l. For M=0 the scalar part already attains the target. The bracket is concave in h. At v=vₑ the two endpoint values on [√(2/3),1] are vₑ and √(1−2q)>vₑ. Specifically 1−3q=q/√3+√(2/3)√(1−2q); squaring with its verified positive sign gives the same smaller root as the tetrahedron certificate. Thus every separating witness is defeated on this class, and the tetrahedron itself attains the minimum. The simultaneous relabeling here is justified by the symmetry of these inputs.

**A slab allowing independent trace and ray perturbations.** Suppose a rank-one input has 1−c₁≤10⁻⁷ and the other four traces obey |c_i−1/2|≤2·10⁻⁷. Project the four rays onto the plane perpendicular to the first ray. Their projected traces d_i satisfy |d_i−1/2|≤3·10⁻⁷. The projected effects sum to the plane identity. For their unit Bloch vectors write m=Σn_i/4; |m|≤2 max|d_i−1/2|. Express n_i as m plus the four signed sums of columns of A by the four-sign Hadamard transform. Comparing their unit squared lengths gives a·b=−m·c and its cyclic permutations. Each column has norm ≤1. Thus G=AᵀA differs from its diagonal by operator norm ≤2|m|. In the polar representation A=O√G (extend O orthogonally), replace √G by the square root of its diagonal. The change has operator norm ≤√(2|m|), by operator monotonicity of the square root applied to the two inequalities differing by 2|m|I. The new signed sums have length √(1−|m|²). Normalizing them gives exact unit disphenoid vectors within |m|+√(6|m|)+|m|² of the old vectors. Their half-trace effects plus the sharp flag define a certified center.

For the original ray, its squared overlap with the flag is ≤10⁻⁷/c_i by completeness. Its projection changes the effect by at most c_i(√h+h) at overlap h. Combining this with the trace and Bloch errors gives the relative radius calculated in flag_bounds(). The inverse-noise test (1−v/vₑ)/3>(2v/u−1)r proves the stated slab at .79313. This covers perturbations of all equal-trace sharp flags.

**A second slab allows unequal qubit traces.** All planar qubit POVMs simulate at w=√3/2. One proof works directly on the dual. Write a qubit witness as t_i I+a_i·σ. If its projective score is ≤2T then |a_i−a_j|≤r_i+r_j, r_i=T−t_i≥0. For planar inputs project the vectors a_i onto that plane. Enlarge the balls of radii r_i about a_i by their least common factor k achieving intersection. For positive radii the minimizing center is a convex combination with weights p_i of at most n active centers, n≤3 in a plane, n≤4 in three-space, by the optimality condition for the maximum squared relative distance. At that center the pairwise variance identity implies

    k² Σp_i r_i² ≤ Σp_i r_i² + (Σp_i r_i)² − 2Σp_i² r_i²
                  ≤ (2−2/n)Σp_i r_i².

Zero radii follow by taking a limit. Rescale the intersection point by w=1/√(2−2/n_max) to obtain a feasible common Helstrom upper bound of trace 2T. This proves the planar result and the universal qubit √(2/3) bound.

A plane simulator at w lifts to a sharp qutrit flag at any b with 3b/(2+b)≤w: on the qubit block send q_b=(1−b)/3 to the flag label and simulate the normalized remaining effects. Assign the flag column the prescribed bottom probabilities. In particular planar qubit flags simulate at .81. For arbitrary five-ray inputs with 1−c₁≤10⁻⁷ and c₅≥.047, project away the dominant flag. If there exists a plane through the Bloch origin such that the absolute normal components of **all four normalized projected Bloch vectors** are at most .006, drop those components. This preserves positivity and completeness and changes each projected effect by at most .003 times its trace. The same inverse-noise residual test proves .79313 throughout this slab.

**Uniform result on the whole flag boundary.** A weaker estimate works without restrictions on the four qubit weights or phases. For qubit rays i,j with ket overlap x, give the ordered pair probability c_i c_j(1−x²)/2. These probabilities sum to one and have marginals c_i/2. Reweight by 1+x and normalize. Two useful qutrit columns can have plane components equal to the selected rays divided by √(1+x), because their Gram defect is positive semidefinite of rank ≤1. Assign the completing column to the flag and average flag phases. The resulting useful plane effects are s' E_i with s'=1/(1+mean x); the useful bottom effect is s' c_i mean(x|i) under the untilted coupling. Each conditional second moment is ≤1/2 by Σ c_j x²=1 and Σ c_j x⁴≥1/2. Hence s'≥s=1/(1+1/√2). Thin to s by occasionally reporting only flag. Use this branch with weight λ=q/(1−s), the ordinary qubit simulator at w=√(2/3) otherwise, where

    q=(1−w)/(2+(1−w)/(1−s)),       b=1−3q > .77465.

The useful top effects are precisely b E_i+q c_i I. The bottom contributions λs c_i mean(x|i) are at most q c_i. The remaining bottom budget can be assigned on the ordinary branch, since the target flag bottom 1−2q is greater than λ. This proves .77465 for every sharp qubit flag and, by projection and the same inverse test, .77 for the entire slab 1−c₁≤10⁻⁷ (use the small-trace result when c₅≤.047). The uniform estimate falls short of the requested .795.

**Why the pair proof does not immediately close unequal traces.** Without the sign-flip symmetry the four witness vectors may have an arbitrary common offset relative to the flag. In the dual ball argument let e_i be active unit contact directions with positive balancing weights p_i, r_i their radii, and write witness vectors as a+(r_i/v)e_i. A support test using the difference axis alone needs √(1−2q)|r_i e_i−r_j e_j|≥v(r_i+r_j). Another test uses l parallel to e_i−e_j and m equal to either sign of the normalized e_i+e_j. Put h=|e_i−e_j|/2, x=|e_i+e_j|/2, R=r_i+r_j, k_i=2v a·e_i. For this test one needs

    √(1−2q) hR + q |xR+(k_i+k_j)/(2x)| ≥ vR.

The verifier supplies four rational unit directions spanning three-space and strictly positive radii, with Σp_i k_i=0 so a common a exists. For **every** pair both tests strictly miss even at v=.79312. This is an obstruction to this particular extension of the pair estimate. Other basis orientations, tilt parameters and outcome assignments remain available. No separation from the actual projective hull is asserted.

## Ray merging and a zero-SDP filter

Suppose two rank-one effects have squared ray overlap ≥1−δ, with δ=1/20000. Write their sum as (C−μ)P+μQ, where C is the sum of their traces and P is the principal eigenray. Since μ(C−μ)=c_i c_j(1−overlap), we have μ/C≤δ and μ≤2δ. The principal Bloch direction in the pair span is a positive weighted sum of the original two unit Bloch vectors. For this acute angle each original projector is at operator distance ≤√δ from P. Drop μQ and whiten by (I−μQ)⁻¹ᐟ². This gives **four rank-one effects**. The principal one is unchanged. Split it in the original trace proportions and apply the .82 certificate. For the split labels the error relative to the original trace is at most √δ+μ/C. For other labels it is at most μ/(1−μ). The center traces are at least (1−δ) times the original ones. The verifier's conservative common relative radius satisfies (2v/u−1)r<(1−v/.82)/3. This derivation avoids invoking a four-label rank-one bound on a rank-two merger.

A complementary polygon collapse need not be a ray collision. With complementary lengths b_i=1−c_i and pair sum length x, the physical squared overlap is [x²−(b_i−b_j)²]/(4c_i c_j). In particular the lower triangle endpoint corresponds to orthogonal qutrit rays when the traces are positive. The exact collision predicate is also usable on pairs other than the two selected for the polygon chart.

There is a simple additional fast test for arbitrary ranks. Take any orthonormal basis with projectors P_k and calculate L_i=ΣP_k E_i P_k. This is a projective simulation by measuring that basis and using probabilities tr(P_k E_i). The traces agree. Keep v of this simulation and apply inverse D_u to the residual. It suffices that (v/u) λ_max(L_i−E_i)≤(1−v)tr(E_i)/3 for every i. Hermitian row sums provide a cheap upper bound. The verifier includes an exact rational five-ray noncommuting example passing at .95. The filter can reject perfectly simulable frames; its failures do not exclude a shape.

## Six-dimensional cell certificate and exact outstanding region

Use coordinates b₁,…,b₄,x,y with b₅=2−Σ₁⁴b_i; 0≤b₁≤⋯≤b₅≤1. All three triples (b₁,b₂,x), (x,b₃,y), (b₄,b₅,y) must satisfy the triangle inequalities. Singular polygons remain in this closed domain. The two remaining coordinates are the two fold angles.

For a shape whose entire node set simulates at b, the uniform angular interpolation condition for zero spatial radius is (1−v/b)/3>(v/u)(1−γ)/2. At b=.88 the regular grids of size 4, 6 and 8 **per angle** each fail even this zero-radius test. Twelve nodes can pass. For the new interior cell 12 rational phases suffice: take tangent-half-angles 0,4/15,11/19 and the four quarter turns. Their polygon contains the disk γ=.965. In five_cell_nodes.json.gz the verifier reconstructs all 35 multisets per node, normalized integer masses and two unit-trace Hermitian slots. It recovers the third by subtraction from I and checks positive definiteness exactly. A positive unit-trace ternary qutrit POVM is projectively simulable: at an extreme point at least one effect is rank one by the traceless support-dimension count, and the remaining two commute on its orthogonal plane. Duplicate labels are merged. Conjugation accounts only for node pairs actually matched. All 144 pairs are covered.

The stored isometry has exact rational entries. The 2×2 folding projectors are enclosed by rational intervals. The reconstructed vertex effect errors, including these enclosures, satisfy the inverse D_u residual inequality at b=.853. Each folding row has form a+z b with orthogonal pieces because the folding projector commutes with the pair Gram. Sampling nodes with mean γz changes that effect by at most (1−γ)c_i/2 and preserves its trace. Each effect involves at most one of the two angles. The complete center fibre therefore simulates at .797, yielding a relative radius .001 at .79313. The node verifier uses the weaker .67 for these transfers.

For the shape interval extension place the left pair sum on the z axis and the right on (sin φ,0,cos φ), with cos φ=(b₃²−x²−y²)/(2xy). For endpoint lengths a,b and sum length l, the first axial component is z=(l²+a²−b²)/(2l), the second l−z, and the radial magnitude is √(a²−z²). Interval widths bound the difference between two raw weighted Bloch vectors, uniformly for identical fold angles: on the left add axial and radial widths; on the right also add (|z|+radial) times the sum of widths of cos φ,sin φ. For the center vector use the sum of the two axes. The code uses rigorous lower and upper bounds for every term. A normalized unit spinor can be rephased to have distance at most the Euclidean distance of its two unit Bloch directions. Thus the error per complementary row is bounded by width(√b)+(raw error+width(b))/min(b). Twice the sum of the five errors bounds the operator distance d of the complementary projections and hence of the qutrit projections.

To align output coordinates let V₀ be a center isometry and P' the nearby qutrit projection. Take the isometry V'=P'V₀(V₀*P'V₀)⁻¹ᐟ². For d<1/2 its distance from V₀ is bounded by d+(1−d)⁻¹ᐟ²−1≤3d. Row outer products consequently differ by at most 6d. The cell checker divides by a lower bound on every center trace and verifies the .001 relative radius across the box. On singular seams this chart-bound test is unavailable; the separate closed-domain halfspaces and sufficient effect tests remain applicable.

The verified closed cell is ∏[j_i/N,(j_i+1)/N], with

    N=8388608
    j=(1117296,1479096,3891522,4476084,1237964,3986227).

The search bisects the dyadic box containing the certified nonsingular reference shape, testing the analytic radius until a box fits. Only this interior path received new angular SDP certificates. There is no exhaustive spatial SDP subdivision.

**Coordinate frontier.** Start with the ordered triangle domain above. Retain the inequalities

    b₅ < 1−.047,
    2−b₁−b₂−x > (1/2)/20000,
    2−b₄−b₅−y > .047/20000.

Remove the verified closed cell. This is exactly the outstanding region of the new **phase-independent shape partition**. The linear collision cuts follow from 1−overlap=(C−l)(C+l)/(4c_i c_j)≤(C−l)/min(c_i,c_j), c₂≥1/2 and c₅≥.047 in the core. The additional framewise tests remove individual configurations in this region when any actual pair passes the overlap criterion, either flag-slab predicate holds, or a candidate pinching basis passes. Earlier fibre and anchor neighborhoods and the cyclic class retain their earlier certificates. Coordinate volume below refers to the stated six-coordinate partition; phase-specific results are not counted as an entire shape.

The original coordinate volume is 1/4320. The outstanding coordinate volume is exactly

    24526778360043509999316593848866186239927152859 / 106168320000000000000000000000000000000000000000000
      − 1 / 8388608⁶.

The verifier obtains these volumes by clipping the unit six-cube with rational halfspaces. It constructs crossing vertices only on edges, identified by five independent shared active normals, and retains the vertices on the closed side. Recursive triangulation cones a face from a vertex over all facets omitting it. The six-dimensional simplex volumes are exact determinants divided by 6!. The entire certified cell lies strictly inside the retained halfspaces, as checked at all 64 corners. Choices of open endpoints affect acceptance on the boundary as specified above and leave the volumes unchanged.

**Numerical evidence.** The new primal SDP scout comprised 32 generic five-ray frames, 32 sharp qubit flags, 32 generic six-ray frames with a pair coarsened into one rank-two outcome, and the explicit extremal example. The minima of the three new groups were approximately .8217724623, .8229831330 and .8696277931, respectively. In the older targeted search the flagged tetrahedron was the overall minimum sample. Outside its previously certified relative ball, an interior sample (index 63 of wall4_five_search.json) reached .7984587451 at approximate coordinates (.0000193640,.498894452,.499576175,.500132120,.498895587,.576610846). Its trace mismatch alone excludes the .001 tetrahedral ball. It lies in the stated outstanding shape region. These are observed values; no minimum over the outstanding continuum was established.

The blockers are the unfilled six-dimensional polytope, the missing uniform sharp-flag estimate at .79313 for arbitrary unequal nonplanar inputs, and the separate mixed-rank stratum. The angular node bound alone gives no spatial radius away from a certified center. The interval estimate on the explicit interior cell demonstrates how small a box the current first-order comparison can require. Extrapolating the numerical tetrahedral minimum would bypass all three issues.
