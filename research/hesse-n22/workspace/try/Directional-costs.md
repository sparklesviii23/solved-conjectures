# Directional costs in ONB selection

Both unrestricted conjectures remain open. The new universal lower bounds are (20081914256430000/30259708415578453) in dimension three and (2855584822613300000/5114592644692534599) in dimension four. The rank-one qutrit pole has the sharper bracket
$$
\sqrt{4/7}\ \leq\ v_{\mathrm{rank1}}\ \leq\ 2\sqrt{2}/3.
$$
The upper endpoint is the exact worst case for equal-trace coplanar qutrit costs. The lower endpoint allows unequal traces and complex configurations spanning the full space. The full-pole minimizer remains unidentified.

## Conventions

Write $Q_i$ for a pure **cost** ray and $P_i$ for a pure **contact** ray, when one is selected. These can be different. Contact means there exist positive effects summing to I with $A_iE_i=0$. For $s_i=\operatorname{tr}A_i$ and $\alpha=(1-v)/d$ the assigned score is the sum of $\alpha s_i-u^*A_i u$ over labeled basis columns. $F_v$ is the maximum of this score. The visibility of a fixed tuple is the largest v in [0,1] with nonnegative maximum. The sign test is homogeneous. Without a scale convention, the literal infimum of $F_v$ is zero in the universally feasible region and is minus infinity whenever a negative tuple exists. The upper-bound examples below use $s_i=1$ throughout. Any zero cost immediately gives a perfect constant-label strategy.

## Two and three rank-one costs

For two nonzero cost rays, contact gives $E_1\phi_1=0$ and $E_1\phi_2=\phi_2$. The rays are orthogonal. Label a basis to exclude both perfectly.

For three, let the columns of $T$ be the normalized cost vectors. Decomposing $G=T^*T$ by the contact effects gives three positive matrices $T^*E_iT$ with row and column i zero. We show $G=C^*C$ for a three-by-three matrix C with zero diagonal. The equality of Grams gives a common unitary between the column configurations even when T is singular, proving perfect ONB exclusion. An orthogonal pair already suffices, so suppose the off-diagonal Gram moduli $a=|G_{12}|, b=|G_{13}|, c=|G_{23}|$ are all positive. The diagonals of the three positive summands, arranged as rows, have the form
$$
 (0,x,y),\quad (z,0,1-y),\quad(1-z,1-x,0).
$$
Positivity implies $xy\ge c^2$, $z(1-y)\ge b^2$, $(1-z)(1-x)\ge a^2$, with all parameters strictly between zero and one. At the given x reduce y to $c^2/x$ and then z to $b^2/(1-y)$. The first two inequalities become equalities and the last still holds. Increase x continuously to one, using these same formulas. The last left side decreases to zero or crosses the required value along the way. At its first equality all three blocks are positive and rank one. Each Gram off-diagonal lives in a different block, so its prescribed complex phase can be retained. Their rank-one factors are the rows of C. This also supplies a short proof of the three-state projection result. [Molina, Quantum 3, 117](https://doi.org/10.22331/q-2019-01-25-117)

## A purity bound from contact and a general binary selector

Choose the density $\rho$ of minimum purity in the convex hull of the cost projectors $Q_i$. Put $t=\operatorname{tr}\rho^2$. First-order optimality gives $\operatorname{tr}(Q_i\rho)\ge t$ for every i. **Contact forces $t\le1/2$.**

Indeed if all rays coincide, contact is impossible. Otherwise $t<1$. If $t>1/2$, the Hermitian $B=\rho-tI$ has one positive and two negative eigenvalues: its top eigenvalue before shifting is at least t, with equality only for a density uniform on its support. The other two are strictly below t. For every i, $\phi_i^*B\phi_i\ge0$ implies that $B^{-1}$ compressed to $\phi_i^\perp$ is nonpositive. To see this, write $B=|B|^{1/2}J|B|^{1/2}$ with $J=\operatorname{diag}(1,-1,-1)$ in its eigenbasis. A vector of nonnegative J form has first component modulus at least the norm of its other two. Every Euclidean orthogonal vector has nonpositive J form by Cauchy–Schwarz. Apply this to $|B|^{1/2}\phi_i$ and $|B|^{-1/2}u$ for $u\perp\phi_i$. Summing over the contact effects gives $\operatorname{tr}B^{-1}\le0$. In fact its numerator after multiplication by $\det B>0$ is
$$
e_2(B)=(1-t)/2-2t+3t^2=(3t-1)(2t-1)/2>0.
$$
This contradiction proves the bound.

If $\rho\ne I/3$, its active decomposition uses at most $m=\min(n,8)$ rays since the trace-one affine space has dimension eight, the active trace hyperplane is proper, and Carathéodory applies on that face. For a decomposition with probabilities p, the average squared separation $1-|\langle\phi_i,\phi_j\rangle|^2$ is $1-t$. Diagonal pairs contribute zero and have weight at least $1/m$. Some pair has separation at least $m/[2(m-1)]$. If $\rho=I/3$, the bound from at most n rays is $2n/[3(n-1)]$, at least as strong.

For a pair with squared overlap x, choose in its span the two orthogonal axes giving equal assigned errors $e=(1-\sqrt{1-x})/2$. These are the eigenaxes of the difference of their projectors, with the lower-cost orientation for exclusion. Assign the common perpendicular column to the larger trace. Total cost is $e(s_a+s_b)$, and the sum of assigned traces is at least $3(s_a+s_b)/2$. The score therefore passes at $v=\sqrt{1-x}$ independently of the trace ratio.

| Number n | Guaranteed pure-cost visibility | Upper information |
|---|---:|---|
| 2, 3 | 1 | Exact |
| 4 | $\sqrt{2/3}$ | $2\sqrt2/3$ |
| 5 | $\sqrt{5/8}$ | $2\sqrt2/3$ |
| 6 | $\sqrt{3/5}$ | $2\sqrt2/3$ |
| 7 | $\sqrt{7/12}$ | $2\sqrt2/3$ |
| 8, 9 | $\sqrt{4/7}$ | $2\sqrt2/3$ |

The upper example for larger labeled counts can simply be split into duplicate labels. This table makes no claim of sharpness for the higher-count unrestricted rows.

## Exact coplanar worst case with equal cost traces

Let all cost rays be in a fixed qubit plane. Compress the contact effects to it. On that plane they are multiples of the orthogonal ray to each cost. Hence zero is in the convex hull of the unit Bloch vectors $r_i$ of the costs. Reduce to at most four by Carathéodory. For at most three, a rank-one qubit exclusion POVM dilates to a qutrit ONB; an antipodal pair suffices in the two-label case.

Otherwise zero is inside a tetrahedron with positive barycentric coefficients. Choose the face plane closest to zero, at distance h. Some vertex has barycentric coefficient at most 1/4. The plane opposite that vertex has distance at most $(1/4)/(1-1/4)=1/3$ by taking the normal component of the barycentric relation. Thus $h\le1/3$. The foot of the closest plane lies in its triangle because the ball centered at zero with radius h lies inside all four halfspaces. The projections of the three face vertices, after subtracting the foot and normalizing, are unit vectors $w_i$ on a circle and satisfy $\sum p_i w_i=0$ for probabilities p. Set $R=\sqrt{1-h^2}$. The three qubit effects $2p_iP_{-w_i}$ sum to the plane identity. Dilate their frame rows with one extra coordinate to form a qutrit ONB (zero rows can be completed as well). The cost on label i is $p_i(1-R)s_i$; the common-flag coordinate has no cost. For equal unit traces this proves visibility at least $R\ge2\sqrt2/3$. For unequal traces $p_i\le1/2$ since the vectors are unit and average to zero, so the same construction gives at least $1-3(1-2\sqrt2/3)/2$.

Attainment uses the regular Bloch tetrahedron $r_i=(\pm1,\pm1,\pm1)/\sqrt3$ with sign product +1. Take the four cost projectors $Q_i=P_{r_i}$ in the qubit plane, each of trace one. For example the contact effects are $P_{-r_i}/2+F/4$ with F the third line. A rank-one contact representation also exists: extend the two orthonormal rows of the four-column antipodal frame by any orthogonal unit row in $\mathbb C^4$. The planar effects are independent, hence the four resulting rank-one effects are independent. Every qutrit ONB strategy uses at most three labels. Include all its labels in one face with center b. The qubit matrix $Y=[(1-R)I+b\cdot\sigma]/2$ lies below every face cost since $|r_i-b|=R=2\sqrt2/3$. The qubit compressions of the ONB sum to I, so the total cost is at least $\operatorname{tr}Y=1-R$. The preceding construction attains equality. Thus $F_v=2\sqrt2/3-v$ for this tuple. It disproves universal exact projective exclusion already at four labels.

## A four-label counterexample spanning the whole qutrit space

For $j=1,2$ take costs on $(\sqrt2 e_0\pm e_j)/\sqrt3$ and contact effects of weight $3/4$ on $(e_0\mp\sqrt2 e_j)/\sqrt3$. The effects sum to I. Any zero-cost unit column has axial weight at most 1/3 by projecting $e_0$ onto the selected kernel. Three orthogonal columns would all have to saturate, so each would be one of the contact lines. No two of those lines are orthogonal.

For an exact quantitative threshold, every distinct triple is equivalent under signs and transverse swaps. Use the two costs with transverse directions $\pm e_1$ and the cost with $+e_2$. Let y be the root in (0.58,0.59) of $8y^3-41y^2+28y-4=0$ and $\tan\theta=\sqrt y$. Write $a=\cos\theta\,e_0+\sin\theta\,e_2$, $b=-\sin\theta\,e_0+\cos\theta\,e_2$. Use columns $(a\mp e_1)/\sqrt2,b$ in the indicated label order. In coordinates $(a,e_1,b)$ the three cost rays have coordinates $(p,\pm t,r),(j,0,k)$ where
$$
p=\sqrt{2/3}\cos\theta,\quad t=1/\sqrt3,\quad r=-\sqrt{2/3}\sin\theta,\quad j=p+t\sin\theta,\quad k=r+t\cos\theta.
$$
The summed cost is $z=(p-t)^2+k^2$. The scalar stationarity relation $jk=r(p-t)$ follows by expanding in $u=\tan\theta$: $\sqrt2(1-u^2)+u=\sqrt2u\sqrt{1+u^2}$. Two squarings yield the displayed polynomial, and the verifier checks the sign choices.

A matching lower dual Y has diagonal $p(p-t),-t(p-t),k^2$ and only one off-diagonal pair $Y_{ab}=r(p-t)$. For each of the first two slacks the assigned column is null and the remaining two-by-two block has diagonals $2pt,r^2-k^2$ with squared off-diagonal $2r^2t^2$. The third slack vanishes on b and has the two positive diagonals checked in the script. Thus all three costs dominate Y, whose trace is z. The binary cost is at least $1-\sqrt{8/9}>z$ by direct two-ray spectra. The exact threshold is $1-z\in(0.99353253641651,0.99353253641652)$. This is an irreducible example, not the stronger coplanar upper bound on the universal infimum.

## Arbitrary costs and a shared basis

For an ordered list of labels, including repeats, put $M_i=\lambda_{\max}(A_i)I-A_i$. The exact cost-adapted optimization has the variational form
$$
\max_{U}\sum_i u_i^*M_i u_i =
\max_{\sum_i\|y_i\|^2=1}\big\|[M_i^{1/2}y_i]_i\big\|_*^2.
$$
Take the Euclidean dual norm of the stack of $M_i^{1/2}u_i$, exchange the two maxima, and maximize the real trace over the unitary group by polar decomposition. Complete any singular partial isometry to a unitary. In dimension three these targets lie in the spans of the contact ray and low-cost complementary eigenvector. The identity permits adaptive triple choice but supplies no uniform expectation estimate by itself.

Both ends of the anisotropy interval admit a quantitative neighborhood. The fixed isotropic simulator's conditional fidelity at visibility .757 bounds the cost on each assigned label by its expected isotropic cost times $1+\alpha_i$, since $A_i\le(1+\alpha_i)s_i(I-P_i)/2$. Using its prescribed marginals, visibility .75 follows if the $c_i s_i$ weighted mean of $\alpha_i$ is at most $7/243$. At the other end, let every $\alpha_i\ge a$. The pure high-cost axes still have contact. In the binary basis of the purity argument each assigned pure error is at most $1/2$. Thus the full trace-normalized error per column is at most $a$ times its pure error plus $(1-a)/2$. This gives visibility at least $a\sqrt{4/7}-(1-a)/2$. Adding two independently optimized pole scores would require a common attaining basis.

For the rare input use $p=(e_1+e_2)/\sqrt2$, rare contact $\epsilon pp^*$ and the three ordinary columns $(I-\epsilon pp^*)^{1/2}e_j$. The rare cost is the unit projector on $(e_1-e_2)/\sqrt2$; the ordinary costs have trace $\epsilon^2$ and are isotropic on their contact complements. Assign the two orthogonal rare-kernel columns to the rare label and their common perpendicular to an ordinary label. Total cost is at most $\epsilon^2/2$ and total assigned trace is $2+\epsilon^2$. The resulting visibility exceeds .99 at $\epsilon=1/10$ and tends to one.

For the flagged qubit tetrahedron use plane identity Q and flag F. Its blind supporting tuple has $x=1/\sqrt3$, $h=\sqrt{2/3}$, $v_0=(1+h)/(4-2h)$, $q=(1-v_0)/3$, $y=v_0(1-h)+q(1-2h)$. The four costs are $A_i=v_0(Q-P_i)+q(2h-1)F$ and $A_f=yQ$. Denote their traces by $s,s_f$. For two tetrahedral rays choose real sum/difference axes $e_+,e_-$ after aligning phases. Assign the pair the columns $e_+/\sqrt2\pm(\sqrt{1/2-z}\,e_-+\sqrt z\,f)$ and give the flag the remaining column $\sqrt{2z}\,e_--\sqrt{1-2z}\,f$. Their score against the original witness $W_i=P_i-hQ,W_f=0$ is $H(z)-2h(1-z)$ for $H(z)=1-(1-x)z+h\sqrt{1-2z}$. Set $\sqrt{1-2z}=h/[2h-(1-x)]$. Relative to the old maximizing score $1-h$, the improvement times $3v_0/(2s+s_f)$ raises the supported visibility of **these fixed costs** to at least .84863876684515. The **measurement** has exact threshold .79845220447136… with its own optimal witness and tilted simulation, as certified independently by the bundled tetrahedron check.

## Unrestricted guarantee from the existing ternary simulator

Work with a rank-one contact frame $c_iP_i$ summing to I and $A_iP_i=0$. Any contact tuple reduces to this setting by spectral refinement, duplicating costs. Extreme weights on the fixed rays have at most $d^2$ nonzero entries by linear dependence, and still give contact. For arbitrary witnesses the Helstrom optimal dual Z gives costs $A_i=Z-D_v(W_i)$ with contact on an optimal POVM. Inverting the depolarization gives the ONB score relative to the optimum after common-matrix gauge and multiplication by v as $(1-v)s_i/d-u^*A_i u$. A nonnegative score therefore proves support-function inclusion.

Let w be the visibility of the fixed Gram simulator and $\bar s=\sum_i c_i s_i/d$. Evaluating its output $D_w(c_iP_i)$ against the assigned score at visibility v gives $(w-v)\bar s$. Its identical-triple draws include an all-i strategy of mass $p_i=3h(c_i/d)^3$, whose score is $-v s_i$. Discard those sub-strategies. The remaining unnormalized score is $(w-v)\bar s+v\sum_i p_i s_i$. Nonnegativity suffices because a convex average cannot exceed the best ONB. The retained mass is positive since $h<1/3$ and $c_i\le1$. This step depends only on the tuple and the fixed simulator.

If the trace ratio exceeds R, take one column through the largest-trace contact ray, give it that label and assign the other columns to a least-trace label. Their cost is at most $s_{\min}$, so $(1-v)(R+d-1)\ge d$ suffices. A zero trace is immediate. Otherwise rescale traces to $[1,R]$, pad the frame to $d^2$ slots with zero weights and dummy unit traces, and set $x_i=dc_i$, of mean one. Use the scalar inequality
$$
 s(x^3-Lx)\ge K(x-1),\qquad x\ge0,\quad 1\le s\le R .
$$
It is affine in s. At each endpoint the minimum of $sx^3-(sL+K)x+K$ is positive if $4(sL+K)^3<27sK^2$. Summing yields $\sum_i p_i s_i/\bar s\ge3hL/d^4$. The two branches therefore certify $v=w/(1-3hL/d^4)$ with the rational inputs below.

| d | w | h | R | L | K | v |
|---|---|---|---|---|---|---|
|3|74377460209/112500000000|31235866817/225000000000|7|.7382|4.1134|20081914256430000/30259708415578453|
|4|28555848226133/51200000000000|2814864813881/24000000000000|6.1|.7684|3.9693|2855584822613300000/5114592644692534599|

These unrestricted improvements use the cost-dependent discard and binary fallback. A uniform gain sufficient for .75 or .65 from independently optimizing the sampled subsets remains unproved.

## Pivot tilt in four dimensions

Choose a unit pivot f from the quadruple. Compress the other three target columns to its orthogonal complement, and take their weighted polar ONB $V_i$. Independent targets have independent compressed columns. For rank deficiency any orthonormal polar completion defines a valid trial. Choose a left singular unit vector q for the least singular value in the compression. Set $a_i=q^*V_i$, $b_i=V_i-a_i q$, $c=\cos\theta$, $s=\sqrt{1-c^2}$. The three columns and pivot become
$$
 b_i+a_i(cq+s e^{i\phi}f),\qquad -s e^{-i\phi}q+cf .
$$
This is a common unitary acting on the q,f plane. For arbitrary Hermitian costs the minimum over phase is $D(c)-2s|Z_0+cZ_1|$, where
$$
 Z_0=\sum_i a_i b_i^*A_i f,\qquad
 Z_1=\sum_i |a_i|^2q^*A_i f-q^*A_f f ,
$$
$$
 D(c)=\sum_i[b_i^*A_i b_i+2c\,\mathrm{Re}(a_i b_i^*A_i q)
 +|a_i|^2(c^2q^*A_iq+s^2f^*A_if)]+s^2q^*A_fq+c^2f^*A_ff .
$$
Testing a cost target L on $[-1,1]$ reduces to $D(c)\le L$ or $(D(c)-L)^2\le4(1-c^2)|Z_0+cZ_1|^2$. The latter is a quartic inequality. Repeated-label alternatives include the least two eigenvalues of a cost difference for (2,2), the least eigenvalue for (3,1), and the shared variational formula above for (2,1,1) with its repeated label.

For Flagged Hesse use the flag pivot. With exact singular values $h,m,e$ from the fixed threshold certificate, the witness score is $3b+e(1-c^2)+(h+m+ec)^2/3$. The negative quadratic coefficient gives the maximizing $c=(h+m)/(3-e)$, strictly between zero and one. At this tilt the supported threshold is $(4c^2-1)/3=0.78233002283305\ldots$. The old certificate replay supplies the matching simulation and witness ceiling. This specific equality imposes no worst-case guarantee on arbitrary quadruples.

## Reproduction

Run the adjacent verify_directional.pyz with Python 3 and assertions enabled. The archive contains the exact rational and interval checks, the fixed Gram and threshold checks used as inputs, the tuple data and this proof note. Analytical reductions over all frames are given above. The minimizer for the full pure pole and any worst unrestricted anisotropic tuple remain unknown.
