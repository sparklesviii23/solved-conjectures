# A shared-cost qutrit lower bound from oriented collisions

Write $v_d$ for the visibility valid for every finite $d$-dimensional POVM. The test below proves $v_3\ge 691/1000$. It also applies to physical rank-one contact frames with fewer rays. All cost traces and complementary eigendirections may vary. The contact reduction and the raw ternary simulator are proved in the earlier [strict-counterexample reduction](../../directional-selection/Strict-counterexamples.md) and [centered-star construction](../../joint-certificates/qutrit-moments/Centered-stars.md).

## Removing some of the ternary measurements

Write $P_i$ for a rank-one kernel, $A_i\succeq0$ for its cost, $s_i=\operatorname{tr}A_i$, and $p_i=c_i/3$, so $\sum p_iP_i=I/3$. Use a vertex of the physical weight polytope, with at most nine positive weights. A zero cost passes by assigning it the entire basis. Normalize $\sum p_i s_i=1$. At trial visibility $v$, the surplus of an assigned projector on report $i$ is $(1-v)s_i/3$ minus its cost. Assume every assignment has strictly negative surplus. Then a nonzero positive mixture of projective strategies also has negative surplus.

For the archived independent three-draw simulator let $w$ denote its raw visibility. Its expected unnormalized surplus is $w-v$. Discard a draw with three identical labels. This increases the surplus by $3vh_*s_i$ on that draw. On a draw with singleton $i$ and repeated label $j$ there are two choices. One can remove the two constant-label constituents of the binary strategy as before. Alternatively one can discard the entire strategy. Each choice leaves an implementable subnormalized mixture. Retain all distinct-label draws.

Here is the exact lower envelope for the improvement, expressed per unit $s_j$. Set $x=\operatorname{tr}(P_iP_j)$, $r=s_i/s_j$, and use coordinates $P_j=|e_0\rangle\langle e_0|$ and $P_i$ on $\sqrt x e_0+\sqrt{1-x}e_2$. Denote the singleton effect of the unnormalized binary strategy by $D$, its diagonal by $d_k$, its $02$ entry by $o\sqrt{x(1-x)}$, and its total by $3hI$. Only this off-diagonal can be nonzero. The repeated effect is $3hI-D$. Their traces are $3h$ and $6h$. Define
$$
 X_0=d_1-(1-v)h,qquad X_1=(1-x)d_0+xd_2-2x(1-x)o-(1-v)h,
$$
$$
 Y_0=(1+2v)h-d_1,qquad Y_1=(1+2v)h-d_2.
$$
These are the two transverse eigenvalues of each signed cost operator. Let $z\in[0,1]$ be the normalized cost mass of $A_j$ on the in-plane perpendicular to $P_j$. Then $z(1-x)=\operatorname{tr}(A_jP_i)/s_j$. At coincident rays either coordinate completion works. The old gain is $v(u r+m+j_0x)$, using the archive's constant-recovery coefficients. The full gain is at least $r\min(X_0,X_1)+(1-z)Y_0+zY_1$. For each rational quadruple in the certificate the larger gain is at least
$$
 a r+b+c x+e z(1-x).
$$
On each overlap interval the checker finds one convex combination of the two gain bounds that dominates this expression for the endpoints of $r,z$ and both singleton eigenvalues. All eight comparisons are affine in $r,z$ for fixed overlap. Degree-four Bernstein control values suffice in $x$. Indeed the diagonal of $D$ has degree at most three, $h$ at most two, and $o$ at most two in these coordinates. The checker determines the allowed mixture weights by exact one-dimensional linear inequalities, including the endpoints $x=0,1$.

## Summing on a physical frame

Write $R=3/(1-v)-2$. Assigning the ray of a greatest-trace cost to its own report and its complement to a least-trace report shows $1/R<r<R$ for any strict counterexample. More generally the same assignment on ray $i$ with complement $j$ gives
$$
 \operatorname{tr}(A_jP_i)<(1-2(1-v)/3)s_j-(1-v)s_i/3.
$$
Averaging over $i\ne j$, using $A_jP_j=0$, gives $s_j>(1-v)/[v(2-3p_j)]$. For the normalized minimum $m_0=\min s_j$, this implies $(1-v)/(2v)\le m_0\le1$. For any bin $l\le m_0\le h_0$, one also has $s_j\le R h_0$ and $p_js_j+(1-p_j)l\le1$.

The quadruple used for the lower bound may be chosen separately for each repeated label $j$. Its singleton partner is averaged over $i\ne j$. Tightness gives $\sum_i p_ix=1/3$ and $\sum_i p_i z(1-x)=1/3$ for that repeated label. For $p=p_j,s=s_j$, its guaranteed contribution, including its share of the raw surplus and the identical-label removal, is therefore
$$
 G(p,s)=(w-v)ps+3vh_*p^3s+
 3p^2\max_{a,b,c,e}
 [a(1-ps)+s\{b(1-p)+c(1/3-p)+e/3\}].
$$
The factor three counts the positions of the singleton. For a bin containing $m_0$ the verifier proves throughout the allowed $(p,s)$ domain
$$
 G(p,s)> T(p-1/N)+U p(s-1),
$$
with two stored rational multipliers. Padding to $N$ labels gives zero on the right after summation. The mixture consequently has strictly positive surplus, contradicting failure of all projective assignments. Dummy labels of zero weight may be assigned the actual minimum trace. The checker works in $3p\in[0,1]$, bounds each cubic in Bernstein form, and uses affinity in $s$. Its acceptance covers continuous parameter intervals.

## Matching the two orientations of a repeated pair

The nine-ray certificate also mixes in a second selection rule. Start with the old constant-branch extraction. For a rational threshold $t$, set $\delta_{ij}=\min(t,p_i,p_j)$. On draws with repeated label $j$ replace a fraction $\delta_{ij}/p_j$ of the old choice by removal of the full binary branch. These are valid probabilities on positive-weight labels. Group the two orientations of each label pair. Write $y=\operatorname{tr}(A_iP_j)/s_i$. For each fixed label $i$ the additional per-unit-cost factor is exactly
$$
 D(x,y)=3vh+(d_0-d_2-2x o)y-v(u+m+j_0x).
$$
Indeed the normal contributions from singleton and repeated roles cancel their $d_1$ terms. The in-plane difference is $(1-x)(d_0-d_2-2x o)$, and its normalized cost mass is $y/(1-x)$ when $x<1$. The expression extends to $x=1$. The verified affine lower bound $A+Bx+Cy\le D$ holds on $0\le y\le 1-x$, with $A\ge0$ and $B,C\le0$.

Put $d_i=\min(t,p_i)$. The balanced improvement before bounding it is $3\sum_i p_i s_i\sum_{j\ne i}p_j\delta_{ij}D(x_{ij},y_{ij})$. Replacing $D$ by its affine minorant, first use $d_i$ for every $j$. Subtract the missing contribution from labels with $p_j<d_i$. The minorant is at most $A$ and $d_i-p_j\le(t-p_j)_+$. Tightness and $\sum_i p_i s_i=1$ yield the additional guaranteed surplus
$$
3\sum_i p_i s_i d_i [A(1-p_i)+B(1/3-p_i)+C/3]-3A\sum_j p_j(t-p_j)_+ .
$$
For each normalized-minimum bin the table stores one convex combination of these threshold rules and the oriented rule. The weight checker splits at the active $p=t$ thresholds before checking its piecewise cubics. No estimated frame probabilities enter the certificate.

For $N=9$ the contact reduction yields unrestricted simulability. For $N<9$ the primary statement is about the number of physical contact rays. In particular any jointly real qutrit input has a real separating witness if it separates at all, by averaging with complex conjugation in the real basis. Its Helstrom optimum admits real rank-one refinement, and a weight-polytope vertex uses at most six rays because real symmetric $3\times3$ matrices have dimension six. A passing assignment for those contacts contradicts that separator. This proves the six-ray lower bound for every jointly real qutrit POVM with any finite number of reported outcomes.

The unmodified ten-coefficient protocol and its previous residual-average certificate were capped below $0.687$. The oriented removal here changes which branches are retained and uses tightness on their complementary costs. Its remaining limitation is visible already on the exact Hesse isotropic contact. At that contact, dropping all repeated draws and retaining all distinct draws with their archived weights has zero expected surplus at $286391707545531/389032572993674\approx0.736164$. This is a ceiling for that fixed average. At Hesse a strategy with at most two distinct reports has total projector fidelity at most two. Above visibility $1/2$ every such strategy therefore has negative surplus. Removing all repeated draws is already optimal among choices that change only the retained mass of those draws. The actual Hesse optimal bases do pass the higher threshold.

## Reproduction

Run `python3 -IS verify_recovery.pyz` from any directory. The archive includes the original three-slot positivity check and all new rational data. The lower bounds for at most six, seven, eight and nine physical contact rays are $141/200$, $7/10$, $139/200$ and $691/1000$, respectively.

## Weight ranges covering the requested fallback values

The same all-distinct strategy gives a stronger labelwise estimate when the physical probabilities lie in a specified interval $[l,h]$. For fixed label $i$ and neighbor $j$, both roles contribute on the same complementary cost $A_i$. For $q=p_i,r=p_j$, their combined cost per unit trace, before the common weights, is $r X+qY$. Here $X$ and $Y$ interpolate between the respective transverse eigenvalues in the same fraction $z$, with $y=z(1-x)$. For $q=l,h$ the checker bounds $r X+qY$ from below by $a_q+b_qx+c_q y$. It suffices to check $r=l,h$ and $z=0,1$, then interpolate the two triples of coefficients in $q$. For each positive label its distinct-draw surplus divided by $p_i s_i$ is at least
$$
 w-v+3vh_*q^2+3[a_q(1-q)+b_q(1/3-q)+c_q/3].
$$
The quadratic is strictly positive throughout each accepted band. In particular all complementary qutrit costs pass at $0.70$ for nine contacts whose effect traces are each at least $0.279$. Indeed this gives $p_i\ge0.093$ and $p_i\le1-8(0.093)=0.256$. The test also passes at $0.75$ for $0.155\le p_i\le0.20$ at every label. These certificates apply to arbitrary complex directions and cost traces. They concern a physical contact frame. Pointwise simulation of an arbitrary input with prescribed effect weights has a different quantifier.
