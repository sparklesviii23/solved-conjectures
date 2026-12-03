# Explicit universal rank-vector construction

For all measurements in dimensions three and four, respectively, the certified visibilities are at least
[
 v_3=148325329/225000000,qquad v_4=14253073847/25600000000.
]
These are feasible lower bounds. The minima over the WH family are higher and are determined separately in WH-global-certificate.md. The verifier and all exact cover data are in verify_global.pyz.

## Why ternary blocks suffice for this construction

Every three-outcome qutrit POVM with unit-trace effects is a convex combination of labeled bases. If every effect has rank ≥2, the sum of dimensions of its traceless Hermitian support perturbations is ≥9, greater than the dimension 8 of the traceless output constraint. It therefore has a nonzero two-sided perturbation. If an effect has rank one, its trace makes it a projector, and on its orthogonal plane the other two are commuting complementary effects of trace one. They are convex combinations of opposite labelings of their common basis. This proves the assertion by extremality. It is also the key exactness property of the qutrit rank-vector SDP of Oszmaniec et al. (https://arxiv.org/abs/1609.06139).

Spectrally refine the input to E_i=c_i P_i, Σc_i P_i=I_N. Use three independent proposal labels with probabilities c_i/N. Their ordered rays are X,Y,Z, repeated labels allowed. The following formulas return **unnormalized** blocks; their actual selection probabilities include the block mass. Write [M]₀=M−tr(M)I₃/3 on the span of the three inputs, extended to a three-dimensional space if necessary. For three cyclic expressions denote by cent the first expression minus their arithmetic mean. Write {A,B}=AB+BA. With six coefficients (a,b,c,e,f,g) set
[
 h=1/3+a(\operatorname{tr}(XY+YZ+ZX)-3/N)
       +b(\operatorname{Re}\operatorname{tr}(XYZ)-1/N^2).
]
For the first output form
[
 F_X=h I_3+
 [\operatorname{cent}\{c X+e\{Y,Z\}
        + f\operatorname{tr}(YZ)X+g(YXZ+ZXY)\}]_0 .
]
Here the outer braces following cent only delimit the entire expression. Define F_Y,F_Z by cyclic permutation. Their sum is 3h I₃ and each trace is 3h. Thus positivity alone makes this a feasible ternary rank-vector block with mass 3h. The actual probability of each ordered tuple is its proposal probability times 3h. The total is one because the rays are independent with mean I_N/N and E h=1/3.

Take coefficients equal to (9998/10000) times the indicated integer row divided by 10000:

| N | a | b | c | e | f | g |
|---|---:|---:|---:|---:|---:|---:|
| 3 | −3718 | 5550 | 18865 | 9787 | −7350 | −3002 |
| 4 | −3144 | 4741 | 15779 | 8186 | −6241 | −2562 |

For N=3, average each block over the other two independent labels. The coefficient on the traceless part of X is 2c/3−4e/(3N)+2f/(3N); the g term averages to zero. To check, the three centered expressions X, {Y,Z}, tr(YZ)X have respective conditional traceless coefficients 2/3, −4/(3N), 2/(3N); each cyclic cubic word has the same conditional average. All remaining contributions are scalar and independent of the ray orientation. Since there are three proposal positions the final visibility is 3/N times the displayed coefficient. Normalization fixes the isotropic term. For any labeled rank vector r, collect the proposal-weighted effects from tuples with that multiset, adding effects with the same label. This explicitly gives every F_{a|r} required in the question, including the binary and deterministic patterns arising from repeated labels.

## Certifying positivity on all triples

Rephase Y,Z so that their inner product is t∈[0,1] and choose an orthonormal basis where their two vectors are (sqrt((1+t)/2),±sqrt((1−t)/2),0). Write p_i for the three diagonal entries of X. Set T=Y+Z, V=YZ+ZY=T²−T and D=Y−Z. Then T and V are diagonal and D has only the real off-diagonal entries sqrt(1−t²) at 1,2. Three times the centered raw terms other than c become, respectively,
[
 2V-\{X,T\},\quad
 2t^2X-(\operatorname{tr}(XT)T-\operatorname{tr}(XD)D)/2,\quad
 TXT-DXD-\{X,V\}.
]
Together with 2X−T for the c term, these give exactly the diagonals and off-diagonal multipliers in triple_minors(). Only the 1,2 element can involve both X₁₂ and its conjugate; the other two off-diagonal entries are real multiples of their corresponding X entries. Consequently the second leading minor and the full determinant are affine in cos(2 arg X₁₂), with the diagonal fixed. It suffices to check its two extreme signs. Zeros of p_i follow by continuity.

Rephase X at each extreme sign to compute determinants with entries d_i on the diagonal and k_ij sqrt(p_i p_j) off it. The square roots cancel from every principal minor. On setting p=(r,(1−r)s,(1−r)(1−s)), the leading minor of order j is a polynomial of separate degrees at most (2j,j,j) in (t,r,s). The script interpolates the exact tensor-product Bernstein controls on the cube from rational values at the unisolvent grid. It recursively applies de Casteljau bisection with downward rounding and accepts only strictly positive lower controls. This proves strict positive definiteness everywhere, including the singular-span limits. Thus h>0.

## Four dimensions: reuse the ternary simulator and the spare line

Let Q be the perpendicular line of the chosen three-dimensional space. Extend the formula by using the same scalar subtractions as in dimension three, with identity I₄. Equivalently the effect is F_X on the three-space, and on Q its scalar is
[
 \mu_X=h-(2e+f)(2t^2-\operatorname{tr}(XT))/9.
]
These scalars sum to 3h. Put K=det(Gram(X,Y,Z))Q and κ=1/3−3a/4−b/16. On the perpendicular line subtract κK from **each** output and assign the released 3κK to a fresh label with probability c_i/4. This is still one randomized basis: simulate the qutrit ternary block on its three-space and adjoin Q with the specified classical probabilities. If the triple is dependent K=0 and the choice of three-space is immaterial.

The determinant is (1−t²)p₃, and μ_X is affine in the p_i. At p₁=1 and p₂=1 the extra scalar is nonnegative by the univariate Bernstein checks. At p₃=1 it is linear in t², equals κ at t=0, and is positive at t=1. Hence μ_X≥κ(1−t²)p₃ everywhere. This argument applies cyclically to all three labels.

The original four-dimensional block is multiaffine in the three projectors. Its averaged nonscalar coefficient is the same conditional expression as above times 3/4. For the added correction, K is the outer product of the Hodge dual of the unnormalized wedge of the three input vectors. Its entries are separately linear in the three projectors. Conditional on X, insert I₄/4 for the other two independent means. In a basis with X on the first axis, exactly two ordered pairs contribute for each remaining perpendicular coordinate, each with mass 1/16. Thus E[K|X]=(I−X)/8. The subtractions gain 3κ/32 in visibility; the sum assigned to a fresh label is isotropic by the same calculation. The total visibility is c/2−e/4+f/8+3κ/32. This gives the four-dimensional fraction above. No claim of exactness of a general four-dimensional rank-vector relaxation is needed.

## Pair cancellation and the trace regimes

There is an independent route above 0.50 in dimension four using the improved qutrit simulator. In the angular rule of Global-frontier.md the remaining positive frame-map coefficient is ck/N on T(E_a)=Σ_i c_i P_i E_a P_i. The following describes one unit of correction before multiplying by ck. For an unordered pair i,j let x=tr(P_iP_j), Π the projector on their span, B>0 fixed, and f(x)=[1−(N−2)B]x+B. Allocate unnormalized effects
[
 (c_i c_j/N)[\mu(x)I+B(1-x)\Pi\ ± f(x)(P_i-P_j)]
]
to the two labels. Here μ(x)=max(0,|f(x)|sqrt(1−x)−B(1−x)). Both effects and the unused complement are diagonal in the binary eigenbasis of P_i−P_j (choose a span basis if degenerate). Give the complement 2B(1−x)(I−Π)c_i c_j/N to fresh outcomes with probabilities [tr(P_i E_a)+tr(P_j E_a)]/2. Count each unordered distinct pair once. At coincident rays all these operators vanish. Fill any unused label scalar budget up to c_a m₀/N with deterministic labels, where μ(x)≤m₀ x. The correction has total mass m₀+B(N−1).

Indeed (1−x)Π=P_i+P_j−{P_i,P_j}. Summation over j gives I+(N−2)P_i, and the corresponding weighted complement sum is (N−2)(I−P_i). Thus the fresh-label contribution has nonscalar term −B(N−2)T(E_a)/N. The difference term contributes −[1−(N−2)B]T(E_a)/N. Including the favorable span term, the new coefficient of E_a is (1+NB)/N. These identities also hold at x=1 with the vanishing convention. For N=4 use overlap s=885/1000 in the angular line rule, B=603/1000 and m₀=1042/10000. The verifier proves μ(x)≤m₀x by substituting sqrt(1−x) and checking both signs on [0,1]. Feeding the certified v₃ into this rule gives v₄>0.501, independently of the stronger ternary construction.

There are explicit improvements in both extreme trace regimes:

* **Balanced.** If m≤(N−1/(2N))/(N²−1), the constraint Σc_i=N with at most N² labels forces every nonzero c_i≥1/(2N). For three identical labels the program outputs that label deterministically and the wedge correction vanishes. Its mass is 3h_same(c_i/N)³, where h_same=1/3+a(3−3/N)+b(1−1/N²)>1/20. Subtract a copy of white noise of weight η=3h_same(min_i c_i/N)² from these explicit deterministic terms, then renormalize. This raises the visibility to v_N/(1−η). It uses the actual trace profile. The inequality Σc_i²P_i≤mI alone does not justify multiplying an arbitrary frame-map error by m: T(I)=I even at m=1/N.
* **Dominant.** If m≥1−10⁻⁸, align the cut with its ray P. The ideal flagged tuple with dominant P and other effects Q E_i Q, Q=I−P, is simulable at b=(N−1)w/(N−w) from the universal complementary bound w: the conditional complementary visibility required is Nb/(N−1+b)=w. Target v=0.70 for N=3 or 0.575 for N=4. Assign all bad ideal labels to the dominant label, where bad means tr(P P_i)>s=10⁻⁵ among the other labels. Their original trace mass is at most (1−m)/s. Use this ideal simulation with weight λ=v/b. For each remaining good label the residual is v(E_i−Q E_i Q) plus a scalar at least c_i(1−λ)/N. The perturbation norm is at most v c_i(√s+s), so the residual is positive. Its operator norm is at most c_i[(1−λ)/N+v(√s+s)]+λ(1−b)c_i tr(P P_i)/N. For a bad label simulate its entire target effect as a binary test of weight at most c_i. The verifier bounds the sum of these operator-norm budgets by 1−λ. For each binary test assign the opposite outcome to the dominant label and fill the remaining mass there. This handles arbitrarily small other traces. More generally the inequalities are strict at m=1 for any v<b if s is chosen small enough, giving a computable near-flag branch.

Use the best available branch per input and the ternary construction elsewhere. Taking a uniform minimum preserves the displayed rational universal bounds; the regime estimates are sufficient bounds and do not locate a global optimizer.

## What limits the construction, and what remains globally open

The verifier supplies six rational positivity tests in each dimension for the six-parameter ternary ansatz. For each test it records the overlap t, squared components of the first ray obtained by normalizing a rational vector, the relative-phase sign, and a rational test vector for the conditional output. Positivity requires 1/3+l_j·x≥0 for the coefficient vector x=(a,b,c,e,f,g). Exact Gaussian elimination gives positive multipliers with Σλ_j l_j equal to minus the visibility objective. In dimension three this gives v<0.666 for the entire ansatz. In dimension four it gives v<0.558 with the stated wedge reassignment: its maximal possible κ is at most h evaluated on an orthogonal triple, which is exactly the κ used in the test. These are limits on the proposed formula, not upper bounds on universal simulability. In particular reaching 0.75 in dimension three needs more than optimizing its six coefficients.

There is **no extremal input saturating the particular reported rational lower bounds**. The Bernstein certificates for the three-space minors are strictly positive on compact domains. In dimension four the extra scalar tests at p₁,p₂ are also strictly positive, and at p₃ the equality at t=0 is built into the choice of κ for every coefficient vector. Its remaining coefficient is strictly positive. A sufficiently small increase in the common coefficient scale therefore preserves feasibility and increases both objectives (the four-dimensional objective has a constant 1/32 and a positive linear part). This observation gives no identity, count, or trace profile for the true global minimizer. The certified intervals for the global infima are [v₃,t₃] and [v₄,t₄]. Hesse itself, with nine traces 1/3, and flagged Hesse, with these traces and one trace 1, realize the respective upper endpoints.

For a general qutrit with nine labels there are 165 rank vectors: 84 ternary, 72 oriented binary and 9 deterministic. WH translations reduce them to 12 ternary orbits (4 collinear and 8 noncollinear), 8 binary and 1 deterministic. The twirled normalized seed has eight real coordinates. The four-real-dimensional pure-seed covering calculation is feasible, as demonstrated by the exhaustive certificate. For general nine-outcome equal-trace pure qutrit measurements the regular stratum instead has 20 real coordinates after common-unitary quotient: 9·4 ray parameters, minus 8 normalization equations, minus 8 common-unitary directions. The count is realized, e.g. at Hesse: the adjoint of the normalization differential has kernel consisting of Hermitians commuting with all the rays, hence only scalars; the common stabilizer likewise has no non-scalar continuous generator. Allowing the traces to vary gives dimension 28 after normalization and quotient. A direct tensor grid in 20 coordinates would take 16²⁰ cells at 16 intervals per coordinate before pruning. This is an obstruction to simply reusing the WH grid, not a computational impossibility theorem.

There is also a precise obstruction to a single affine WH seed lift at the sharp qutrit threshold. Average such a proposed lift under common Weyl conjugations of the input/output (labels fixed), which leave the nine target equations equivariant. Each rank weight, being Weyl-invariant and affine, is constant on trace-one seeds. For each active ternary pattern, its normalized effect map is then affine, positive, trace preserving and unital after linear extension (Weyl irreducibility). At the nine Hesse inputs, exact contact with the Hesse witness forces pure polar-column output projectors. Indeed the optimal independent triple has dual operator (tr sqrt(AA*)/3)sqrt(AA*), with a one-dimensional kernel after subtracting each individual ray projector; the constant diagonal spectral projectors give equality by the rank-one inverse criterion. All other types score strictly less. For a positive unital trace-preserving map L, tr X²−tr L(X)² is a positive quadratic form on Hermitians, by the Schwarz inequality for a single Hermitian (or compression of its spectral resolution). Equality on the nine spanning Hesse projectors forces this form to vanish everywhere. In particular the output Weyl orbit would also be a SIC. This is false for the polar triple (0,1,3): the squared overlap of its first polar column with its Z translate lies strictly between 0.14 and 0.16, verified in the interval calculation. The independent triples are equivalent under affine Clifford symmetries of the nine Hesse projectors, which preserve the property of having a SIC Weyl orbit. This rules out a common affine lift of this kind and explains why the sharp WH result uses different feasible mixtures on different regions.
