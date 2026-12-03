# Simultaneous exclusion of all 165 certificates for a variable irreducible nine-label family

Five fixed qutrit rays and two independently variable binary measurements on overlapping planes give a family that is simulable at $83/100$. In the rank-one case each plane may use any complex orthonormal pair in coefficient coordinates. One explicit member has nine independent Hermitian projectors, which certifies both extremality and irreducibility. Every normalized nine-effect POVM within $1/8000$ per effect in operator norm of any rank-one member is simulable at $0.793129$, above Hesse. Independent perturbations may change every cost orientation, trace, or rank.

The two planes have coordinate axes $(0,1)$ and $(1,2)$. On one such plane set $V=\operatorname{diag}(a,b)$ in those coordinates and embed the output in the qutrit. The pair effects are $VBV^*,V(I-B)V^*$ for any $0\preceq B\preceq I_2$. The two pairs have independent $B$'s. The rational amplitudes in [the frame file](frame.py) and the five fixed rank-one effects have total sum $I$. In particular the pairs' sums, and all other effects, are independent of the two binary choices. Positivity and normalization are checked before the simulation.

## A positive qubit map and a ternary dilation

Write $P,Q$ for the two coordinate projectors of a plane, $F=I-P-Q$, $l=a^2$, $r=b^2$, $L=\max(l,r)$, $s=\min(l,r)$. At prescribed visibility $v$ set $\alpha=(1-v)/3$. The certificate uses two different projective branches.

* At mass $m$, apply a binary qubit effect on the plane. The unnormalized effect for $B$ has diagonals $(m-d)B_{11}+dB_{22}$ and $dB_{11}+(m-d)B_{22}$, and off-diagonal $(v-h)abB_{12}$. It defines a positive map sending $I_2$ to $m I_2$ because $0\le d\le m$ and $(v-h)ab\le m$. In Bloch coordinates its normalized action scales the two transverse coordinates by $(v-h)ab/m$ and the longitudinal coordinate by $1-2d/m$, each of modulus at most one. The binary measurement therefore has a projective implementation by measuring its eigenbasis and randomizing the report. Assign its spare qutrit column according to the certified fixed distribution. A zero mass is omitted.
* At mass $hL$, first take $B$ to be a rank-one projector. The plane effects $VBV^*/L$, $V(I-B)V^*/L$, and $(L(P+Q)-VV^*)/L$ are positive of rank at most one and sum to the plane identity. Their frame has two orthonormal rows, so completing those rows to a three-by-three unitary gives a labeled qutrit basis. Dephase across the plane and its spare line using two equiprobable signs. Scaled by $hL$, the first two effects have plane blocks $hVBV^*$, $hV(I-B)V^*$ and spare-line populations $h(L-\operatorname{tr}VBV^*)$, $h(L-\operatorname{tr}V(I-B)V^*)$. The third outcome has fixed effect $h[(L-l)P+(L-r)Q+sF]$. Give it the certified fixed distribution. A general binary $B$ follows by spectral decomposition and stochastic relabeling of the projective binary measurement.

After subtracting these branches, the only dependence on $B$ is classical. For its first output the remaining effect is $B_{11}K_1+B_{22}K_2$, where
$$
 K_1=((v-h)l-m+d)P-dQ+\alpha l I-h(L-l)F,\qquad
 K_2=-dP+((v-h)r-m+d)Q+\alpha r I-h(L-r)F.
$$
Use the complementary probabilities for the second output. This calculation is immediate for rank-one $B$, for which $B_{11}+B_{22}=1$. The linear map on a general binary effect follows by applying the same final stochastic relabeling to the two spectral outcomes. The five fixed targets are their ordinary depolarizations. This leaves a **single fixed nine-label simulation** to verify across both continuous parameters. Its labels consist of the four $K$'s and the five fixed targets, after removal of the distributed spare and third outputs.

## Exact verification

The rounded binary atoms have positive effects and scalar sum. Their spectral bases implement them. The ternary atoms have three positive effects of common trace and scalar sum. Extreme trace-one qutrit triples are projective by the rank and support-variation argument. The checker makes their traces exact, pads them to positive definiteness, and weights them using rationals. It verifies each remaining effect $R_i$ has $D_3(R_i)\succ0$, and that the sum of the residual is a positive scalar times $I$. Universal simulability at $1/3$ then realizes the residual. This proves the entire nine-outcome affine family at once. The numerical optimization in the proposal script supplies coefficients only. [Exact checker](verify_refinements.py)

For the perturbation claim let $w=83/100$, $v=0.793129$, and let $c$ be the least of the five fixed traces and the four squared amplitudes. Every effect of a rank-one family member has trace at least $c$. Keep weight $v/w$ of its $w$ simulation. For a perturbation $\Delta_i$ of this effect the residual after inverse $D_{1/3}$ has least eigenvalue bounded by $(1-v/w)c/3-(6v-1)\|\Delta_i\|_{\rm op}$. The checker proves strict positivity at the stated radius. The corresponding normalized residual is a POVM.

## Four dimensions

Adjoin a sharp orthogonal flag to any family member. On the qutrit block the useful targets have total mass $(3+u)/4$ and their normalized visibility is $4u/(3+u)$. Choose $u=3w/(4-w)=249/317$, implement the qutrit mixture, and independently use the required classical label probabilities on the spare flag column. This gives a projective simulator for all witnesses at a visibility above the flagged-Hesse threshold. For rank-one members the same inverse-noise proof in dimension four verifies an open per-effect operator radius $1/200000$ at $0.782331$. [Arithmetic and data](fixed.json.gz)
