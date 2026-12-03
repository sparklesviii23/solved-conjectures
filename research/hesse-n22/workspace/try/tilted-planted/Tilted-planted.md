# The exact finite floor of one-plane tilting

For the 52 archived POVMs, the 204 archived contact tuples and the fresh 216 contact proposals, the qutrit floor is exactly Hesse’s threshold. In dimension four the floor is strictly below flagged Hesse. Two orthogonal qubit tetrahedra attain it. Their **unrestricted** threshold is above flagged Hesse. The distinction persists with arbitrary phases, adaptive complementary bases, all label assignments and positive diagonal weighting of independent polar subsets.

| Certified quantity | Dimension three | Dimension four |
|---|---:|---:|
| Finite tilted-union floor | 0.79312841385727… | 0.77365820062491… |
| Polynomial-free unrestricted lower bound | 0.595725 | 0.496478 |
| New ququart recursion with the previously certified qutrit input 0.67058554076 |  | 0.520075 |
| Previous overall lower bound, for comparison | 0.67058554 | 0.56100229 |

The last two lines refer to different proofs. The new recursion improves the former polynomial-free bounds 0.59419 and 0.49541, and the corresponding mixed-input recursion 0.51943. The older overall bounds are stronger. The universal thresholds and the worst case over all contact frames remain open.

## Basis convention and the finite checks

Up to column phases and permutations, a Givens basis has pivot row supported on two columns. In the symmetric Hadamard construction the distinguished column has arbitrary pivot modulus and the next two columns have equal pivot moduli. In dimension four we include both the embedded version with a spectator and the equal-amplitude three-column version. Thus the complete row profiles used in the ququart upper certificate are
$$
 (z_0,z_1,0,0),\quad(z_0,z_1,z_1,0),\quad(z_0,z_1,z_1,z_1).
$$
Each normalized row of these forms can be completed by an arbitrary left unitary on the pivot complement. Conversely, tilt into the normalized sum of the equal-modulus slots and change the adapted complementary basis to realize any such completion. If a general second unitary on the complement after tilting were allowed, its first row could distribute the tilt among the columns with *arbitrary* amplitudes. The upper certificate uses the specified symmetric redistribution.

* All 96 archived qutrit and 108 archived ququart contact tuples have explicit ordinary polar bases with contact visibility above 0.924532 and 0.898694 respectively.
* The fresh search made 12 proposals per outcome count for all six qutrit counts and twelve ququart counts. It perturbed both the complex frame and the cost factors, retaining the incumbent with lowest priced visibility. Pricing included all ordinary subset polars, all binary ranks and Givens responses in adapted compressed eigenspaces. This is a numerical search objective. The final verifier tests every proposal, including rejected mutations. The polar lower certificates exceed 0.930751 and 0.912977 respectively. Whitening the rounded input defines an exact POVM. Projection of the cost factors defines exact PSD contacting costs. A connected nonzero-overlap graph and a strict inequality between two frame weights certify irreducibility and unequal traces on every fresh proposal.
* On the archived **input POVMs**, walk-3-9 exceeds 0.79518 and axial-3-200 exceeds 0.79346 by new explicit mixtures. For a rounded tilted basis we take its exact polar, project the pivot row onto the stated equal-modulus profile and normalize. Aligning the two rows by a unitary perturbs every column by at most twice the row distance. The verifier propagates these distances into the inherited planted tomography repair. This supplies exact simulations at the lower bounds. It also rechecks the other archived mixtures that already suffice.
* For qutrit Hesse an independent Hesse triple has equal diagonal in the square root of its Gram matrix. Its polar, twirled with the labels, attains the Hesse support ceiling. Equivalently its visibility is the largest root of $72t^3-36t^2-18t+1=0$. For flagged Hesse the exact Milestone 1 seed has pivot flag row of moduli $(u,\sqrt{1-u^2}/\sqrt3,\sqrt{1-u^2}/\sqrt3,\sqrt{1-u^2}/\sqrt3)$, since every entry of the relevant Gram eigenvector has squared modulus $1/3$. Thus the entire attaining twirl is symmetric-tilted. The one-flag and two-flag tetrahedral seeds from the ladder certificate use the two-way equal split, giving 0.79845220447136… and 0.78558330492978… respectively. The axial-3-500 fixture is the one-flag tetrahedron up to a qubit unitary. All of these comparisons are replayed from embedded data.

For the qutrit Hesse ceiling, take three distinct labels with ray-column matrix $H$ and Gram matrix $G$. The diagonal of $\sqrt G$ is constant because the diagonals of $I,G,G^2$ are constant. With $k=\operatorname{tr}\sqrt G/3$, the majorant $k\sqrt{HH^*}$ dominates every selected projector by the rank-one inverse test on the support, and a polar basis attains its trace. Independent triples have determinant $3/8$. Dependent triples have nonzero Gram eigenvalues both $3/2$ and score two. Two or fewer distinct labels score at most two since the sum of overlaps assigned to each label is at most one. The independent-triple score is strictly larger. The labeled Hesse twirl fixes each trace and makes the perpendicular component scalar, so the attained score gives the fixed input visibility.

Projective simulation here allows classical randomization of bases and postprocessing of outcomes. [Oszmaniec et al., *Simulating positive-operator-valued measures with projective measurements*](https://arxiv.org/abs/1609.06139)

A contact lower certificate prices one labeled basis. A fixed-input lower certificate instead reproduces all noisy effects simultaneously. The frame floor uses the latter certificates. Separate primal mixtures for the frames underlying all 420 contact tuples are included in the replay. This matters because a good response to a single contact tuple need not simulate its input POVM.

## Two orthogonal tetrahedra

In each qubit plane take four tetrahedral effects $P_i/2$. Let $D_i$ be the projector on the plane containing label $i$. Use trace-one costs
$$
 A_i=a(D_i-P_i)+b(I-D_i),\qquad b=(1-a)/2.
$$
For a labeled basis let $T$ be its total own-perpendicular mass and $B$ its total other-plane mass. Its cost is $aT+bB$. The target cost is $1-v$ for every $a$. Twirl under independent tetrahedral rotations, a relative block phase and block exchange, carrying the labels along. Each output has trace $1/2$ and coefficients $T/8$ on its own perpendicular and $B/16$ on each opposite-plane axis. Thus $T=B/2$ gives exactly the target at $v=1-T$. Opposite signs of $T-B/2$ for two strategies allow exact interpolation.

Put $x=1/\sqrt3, p=\sqrt{(1+x)/2}, q=\sqrt{(1-x)/2}, r=\sqrt{8/9}, K=2/3$. A pair of tetrahedral rays can be phased to have coordinates $(p,\pm q)$ on its sum and difference axes.

**Three columns against one.** When the singleton uses a contact ray in its own plane, assign the three other columns to the opposite tetrahedron. In the latter plane project them to the face trine with weights $2/3$, using the remaining own line for its Naimark completion. This planted basis has $B=1,T=1-r$, hence cost $L(a)=b+a(1-r)$. For any three opposite labels, including repeats, choose a tetrahedral face containing them. Its Bloch center has norm $1/3$ and its circumradius is $r$. The three opposite perpendicular costs have a common minorant of trace $a(1-r)$ and largest eigenvalue $a(1-r+1/3)/2$. This follows by subtracting the common Bloch center and taking the two eigenvalues. If the singleton leaks mass $s$ into the opposite plane, the total wrong-plane mass becomes $1+2s$, and the minorant loses at most $sa(1-r+1/3)/2$. The verifier checks $2b>a(1-r+1/3)/2$ at the restricted kink. This proves the lower cost bound $L(a)$ for the entire three-against-one class there.

**Two columns against two with a Givens pivot.** Assign the two columns containing the pivot to a pair of distinct own labels including that pivot. Their span is the pivot and a unit vector with own-perpendicular mass $z$. The other two columns use distinct opposite labels. Their total wrong-plane mass together with the first pair is $2(1-z)$. On the first span the compressed difference of the two ray projectors has trace $K(1-z)$ and determinant $-Kz$. Binary diagonalization gives the minimum own-perpendicular mass there as
$$
 f_1(z)=\tfrac12\left[K+(2-K)z-\sqrt{K^2(1-z)^2+4Kz}\right].
$$
On the opposite plane the remaining columns have combined trace $1+z$ and sum bounded by the identity. Average under the swap of the two rays and complex conjugation in their phased coordinates. The two effects then have common diagonal $U,V$, with $U+V=(1+z)/2, U,V\le1/2$, and off-diagonal modulus at most $\sqrt{UV}$. Their own-perpendicular cost is at least $2(q\sqrt U-p\sqrt V)^2$ after choosing the favorable off-diagonal sign. Minimization gives the convex lower bound $f_2(z)=(p\sqrt z-q)_+^2$. For $p\sqrt z>q$ equality uses $U=1/2,V=z/2$. Choose the opposite difference axis for the leakage direction, take the symmetric opposite pair, and diagonalize the first pair as above. The two equalities hold in one Givens basis.

Write $F=f_1+f_2$. The two-against-two cost has lower bound $aF(z)+(1-a)(1-z)$. It is convex in $z$. The radical in $f_1$ is strictly concave since the quadratic under the radical has $4AC-B^2<0$. On the positive branch $f_2''=pq/(2z^{3/2})>0$. Define $z_*$ by
$$
 F(z_*)-(1-r)+(1/2-z_*)F'(z_*)=0,\qquad .92<z_*<.94 .
$$
The derivative of the left side is $(1/2-z)F''(z)<0$ there. Interval bisection verifies existence. Set $a_*=1/(1+F'(z_*))$. At $a_*$ the Givens curve is stationary in $z$ and meets the planted line at exactly $L(a_*)$. The two slopes in $a$ have opposite signs. Twirling and mixing the two bases therefore achieves the target. The exact restricted floor is
$$
 1-L(a_*)\in (0.77365820062490,\ 0.77365820062492).
$$

**Excluding all competing bases.** Every independent four-ray subset contains two rays per plane. Positive weighting preserves its block polar. A binary optimum also has a block basis by diagonalization. For a block basis, two own labels cost at least $a(1-\sqrt{2/3})$ per plane, including repeats. Using any opposite label costs at least $b$ in its plane. Twice the smaller of these lower bounds exceeds the kink cost.

For the tilted branches the program enumerates all $8^4$ labelings per pivot profile. Use block exchange and rotations to take the pivot as the first coordinate. The even tetrahedral permutations fixing it act on its own labels, with an independent even tetrahedral permutation on the other labels. Equal slots and unused slots can be permuted. This leaves 190, 190 and 92 route representatives in the three profiles. The two analytic classes above cover the tied cases. For each other representative take the row-major vectorization $u$ of its unitary and put $C_{is,jt}=\delta_{st}(A_{\ell_s})_{ij}$. Column rephasing can make the equal entries of the pivot row identical. The columns of the integer map $J$ span this linear constraint and the required zeros; the two free row coefficients may be complex. Stored Hermitian $Y,T_0$ obey
$$
 J^*(C-Y\otimes I-I\otimes T_0)J\succeq0,\qquad
 \operatorname{tr}Y+\operatorname{tr}T_0>L(a_*).
$$
Here $Y$ includes the explicitly subtracted safety allowance. Both marginal expectations on a unitary are traces, so the inequalities apply to every allowed completion. The checker uses radical enclosures, integer Hermitian elimination and exact rational trace comparisons. The search solver's optimum and duality gap do not enter the proof.

**Unrestricted projective visibility.** In both planes choose a pair of distinct rays. Rotate their two *difference axes* together with cosine $c$ and sine $\sqrt{1-c^2}$. Take the symmetric pair built from each unchanged sum axis and its rotated difference axis, assigning the columns to that plane’s two labels. This gives $T=2(pc-q)^2, B=2(1-c^2)$. Choose the positive root of
$$
 (1+2p^2)c^2-4pqc+2q^2-1=0.
$$
Then $T=B/2$, so twirling attains $v=c^2$. For the upper bound take $a=c/[(1+2p^2)c-2pq]$. In the two-pairs pattern each plane admits a common diagonal minorant with entries
$$
 y_-=b,\qquad y_+=aq^2-(apq)^2/(ap^2-b).
$$
The denominator is positive, $y_+<b$, and the own-label Schur complements vanish. Since $c=apq/(ap^2-b)$, the own-column projected vectors annihilate those slacks. The opposite leakage uses the $b$ eigenspace. Thus the displayed basis attains the minorant trace exactly. The remaining patterns are strictly excluded by the same integer matrices test with $J=I$, now allowing every basis. The resulting **exact unrestricted threshold** lies in $(0.78558330492977,0.78558330492980)$. It exceeds the 0.785523 estimate in the request. For the *fixed contact tuple* exposing the restricted kink, set $a=a_*$ and $c'=apq/(ap^2-b)$. The same two-pair minorant is attained by rotating the difference axes with cosine $c'$. A repeated own label in a plane admits a minorant with eigenvalues zero and $b$, so repeats cost strictly more. Three-against-one costs at least $L(a_*)$, and all four labels on one plane cost at least $2b$. The unrestricted contact visibility of this very tuple lies in $(0.78631534898194,0.78631534898197)$. The fixed frame and its restricted exposing tuple both clear flagged Hesse when the basis is unrestricted.

## Directional failure and the second moment

Let the contacting Parseval rays be $c_i P_i$, let $A_i\psi_i=0$, $A_i\succeq0$, and put $s_i=\operatorname{tr} A_i$, $t=(1-v)/d$. A strategy passes when its total cost is at most $t$ times the sum of its assigned traces, counting multiplicities. A zero cost permits a constant label. For positive costs the contact reduction of the Helstrom separation problem is valid for an arbitrary outcome count: spectrally refine a kernel POVM and choose extreme nonnegative Parseval weights, leaving at most $d^2$ rays. Original labels can be recovered by merging. This step also permits repeated original labels in a basis.

At pivot $i$ choose $e\perp\psi_i$ and give the unrotated residual columns any labels. Put $\ell=\langle e,A_i e\rangle$, $a=\langle\psi_i,A_j\psi_i\rangle$, $b_e=\langle e,A_j e\rangle$, $g=\langle\psi_i,A_j e\rangle$. Set $H=t\sum_{\rm all\ columns}s_{\rm label}-C_{\rm residual}$. Strict failure for every rotation of these two columns is **equivalent** to
$$
 a+\ell-H>0,\qquad b_e-H>0,\qquad
 |g|^2<(a+\ell-H)(b_e-H).
$$
Indeed the optimum is $\ell+\lambda_{\min}((A_j-A_i)|_V)$. The conditions are the positive-definiteness test after shifting that compression by $(\ell-H)I$. The favorable phase gives a linear gain at zero angle whenever $g\ne0$. Other residual assignments change $H$ and can tighten this test. For a norm bound one may choose $e$ parallel to $Q_i A_j\psi_i$ whenever the vector is nonzero. The right side still depends on that direction.

If all other columns are assigned $j$, varying $e$ and the rotation can put the column assigned $i$ on **any** unit vector. Interchanging $i,j$ gives the opposite spectral bound. With $B=A_j-A_i$ this yields
$$
 -kI\preceq B\preceq hI,\quad h=[1-(d-1)t]s_j-ts_i,\quad k=[1-(d-1)t]s_i-ts_j.
$$
The commuting product $(hI-B)(B+kI)$ is positive. Evaluate it on $\psi_i$. With $a_{ij}=\langle\psi_i,A_j\psi_i\rangle$, the exact variance satisfies
$$
 \|Q_iA_j\psi_i\|^2=\langle\psi_i,A_j^2\psi_i\rangle-a_{ij}^2
 \ \le (h-a_{ij})(k+a_{ij}).
$$
Consequently
$$
 \operatorname{tr} A_j^2\ \le\sum_i c_i[h k+(h-k)a_{ij}].
$$
Both $h$ and $k$ inside the sum are pair-specific. The contact kernel also gives $a_{ij}^2\le(1-x_{ij})\langle\psi_i,A_j^2\psi_i\rangle$, with $x_{ij}=\operatorname{tr}(P_iP_j)$, by Cauchy on $Q_j\psi_i$. No estimate assumes that the contact bases diagonalize the costs.

For comparison with the weighted polar, put $S=\sum c_js_j$ and let $p$ be the average of $\operatorname{tr}[(A_j/s_j)^2]$ (the trace of the matrix square), with weights $c_js_j/S$. For unit trace on a space of dimension $d-1$, Cauchy on the other $d-2$ eigenvalues gives
$$
 (d-1)\lambda_{\max}\le 1+\sqrt{(d-2)((d-1)\operatorname{tr}[(A_j/s_j)^2]-1)} .
$$
Concavity of the square root and the existing isotropic weighted-polar/binary theorem at $u=.757/.723$ give the visibility test $1-(1-u)[1+\sqrt{(d-2)((d-1)p-1)}]$. The pair-specific upper bounds above can be substituted for the purities. The numerical universal gains in the table follow already from the following variance, binary and planted tests.

## A universal trace-dispersion certificate

Normalize the smallest trace to one, write $A_0$ for such a cost, and put $R=1/t-d+1$, $M=\max_j s_j$, $L=1-(d-1)t$. All-j failure gives $M\le R$. Put $b_j=\langle\psi_j,A_0\psi_j\rangle$, $e_j=\langle\psi_j,A_0^2\psi_j\rangle$, $g_j=t(R-s_j)$, $k_j=Ls_j-t$. The variance bound yields $b_j\le g_j$ and $e_j\le g_jk_j+(g_j-k_j)b_j$. Choose $\lambda=1/R$. Since $1+\lambda(g_j-k_j)\ge0$ and $g_j\le v$,
$$
 b_j+\lambda e_j\le g_j+\lambda g_j^2\le t(1+\lambda v)(R-s_j).
$$
At the same time $\sum c_j(b_j+\lambda e_j)=1+\lambda\operatorname{tr}A_0^2\ge1+\lambda/(d-1)$. This uses both exact frame moment identities. Dropping the off-diagonal term in the second moment would invalidate the identity.

Take a highest-trace pivot $h$. Compare the basis with label $h$ on its pivot and default label 0 elsewhere, switching the column along $Q_h\psi_j$ to $j$. Write $x=x_{hj}$ and $e=Q_h\psi_j/\sqrt{1-x}$. Failure gives
$$
 (1-x)\langle e,A_0e\rangle
 \le (1-x)[g_h-b_h-t(s_j-1)]+x a_{hj}.
$$
Here $(1-x)\langle e,A_je\rangle=x a_{hj}$ follows from the kernel equation. Also $a_{hj}\le g_h+L(s_j-1)$. Split $\psi_j$ into its pivot and orthogonal parts in the $A_0$ seminorm. The squared triangle bound gives $b_j\le2x b_h+2(1-x)\langle e,A_0e\rangle\le4g_h+2L(s_j-1)$. For $x=1$ the bound follows from $b_j=b_h$. Since $0\preceq A_0\preceq I$, this is also a bound for $e_j$.

Partition $[1,R]$ into 20 closed intervals. In a cell $m_{\rm lo}\le M\le m_{\rm hi}$, both tests imply $b_j+\lambda e_j\le f(s_j)$ with
$$
 f(s)=\min\{t(1+\lambda v)(R-s),\
 (1+\lambda)[4t(R-m_{\rm lo})+2L(s-1)]\}.
$$
Let $m_1=\sum c_j^2s_j/S$. We certify $m_1>m$ by supplying $\mu\in\mathbb R,\nu\ge0$ per cell such that
$$
 \mu d+\nu[1+\lambda/(d-1)]>
 d^2\max_{1\le s\le m_{\rm hi}}\frac{(sm+\mu+\nu f(s))_+^2}{4s}.
$$
Completing the square in each nonnegative $c_j$ gives the result using $\sum c_j=d$, $\sum c_j f(s_j)\ge1+\lambda/(d-1)$ and at most $d^2$ labels. On each affine piece of $f$ the displayed summand is convex (the perspective of the squared positive part). Endpoints and the clipped intersection of the two lines therefore suffice. Only the rational multipliers from the numerical proposal enter the verifier.

For clarity, the final planted/binary contradiction uses $\rho=\sum c_ic_j x_{ij}a_{ij}/S$. The generalized characteristic polynomial of the difference compressed to the two contact rays has spread squared
$$
 [(1-x)(a_{ij}+a_{ji})^2+x(a_{ij}-a_{ji})^2]/(1-x)^2 .
$$
Its spread is at most $h+k=v(s_i+s_j)$. Under the probability law $c_ic_ja_{ij}/S$, Jensen for $x/\sqrt{1-x}$, then the symmetrized spread test, give $\rho/\sqrt{1-\rho}\le v(1-m_1)$. Parallel contacts have zero cross costs. In the uniform planted strategy, simulate the compressed contact POVM at visibility $w$ in dimension $d-1$. Averaging its intended-label score over pivot probabilities $c_i/d$ gives visibility $K(1-\rho)$, $K=[1+(d-2)w]/(d-1)$. This follows by summing the compressed signal cost $w x_{ij}a_{ij}$ and the compressed noise cost $(1-w)(1-x_{ij})(s_j-a_{ij})/(d-1)$ with the Parseval identities.

Set $z=1-v/K$ and use $m=1-z/(v\sqrt{1-z})$ in the square-completion test. The strict bound $m_1>m$ forces $\rho<z$. Thus either a tested basis already passes or the planted strategy strictly passes. The checker verifies all 60 cells using exact fractions and outward radical enclosures. The qubit input can also be obtained directly. In Bloch coordinates the positive contact weights have zero barycenter. With at most four rays some pair has dot product at most $-1/3$, by expanding the squared barycenter and using $\sum p_i^2\ge1/4$ for normalized weights. The qubit binary visibility of that pair is $|s_i n_i-s_j n_j|/(s_i+s_j)$, minimized at equal traces for a fixed dot product. This gives $\sqrt{2/3}$, attained by the equal-trace tetrahedron. The qutrit input is the qubit coefficient $\sqrt{2/3}$. The two ququart runs use the new qutrit bound or the stronger externally replayed qutrit theorem.

## Scope of the obstruction

The algebraic tuple $A_i(a_*)$ is an exact finite-corpus bottleneck. It rules out proving the ququart conjecture by universal sufficiency of this tilted union. Its unrestricted contact visibility and its fixed-input projective threshold both exceed flagged Hesse. At the lower universal targets .75 and .60–.65 this tuple passes. The analytic relaxation discards the residual-label dependence of the full determinant test in its purity estimate, among other losses. For instance on the qutrit Hesse frame the two-design identity gives $\rho=1/4$ and the uniform planted formula gives only $3(1+\sqrt{2/3})/8$, while an ordinary polar reaches $t_3$. This identifies a concrete analytic loss on an exact frame. There is also an exact reason that no contact tuple makes the purity lower bound and the summed trace envelope simultaneously tight at these trials. Purity equality forces $A_0=Q_0/(d-1)$. Some $j$ has $b_j>0$ because $\sum c_jb_j=1$. For that $j$, $e_j=b_j/(d-1)<b_j$, so the switched-column upper branch is strict. Equality in the other branch would require $b_j=g_j$ (its coefficient is strictly positive) and $g_j^2=vg_j$. This forces $b_j=v$, contradicting $b_j\le1/(d-1)<v$. Consequently no physical tuple saturates *all* these inequalities simultaneously. The location and value of the unrestricted worst case for the actual portfolio are still unknown. In particular, these certificates do not decide whether the portfolio always reaches .75/.60–.65.

Run the archive with Python's standard library and assertions enabled:

    python3 -IS /absolute/path/to/verify_tilt.pyz
