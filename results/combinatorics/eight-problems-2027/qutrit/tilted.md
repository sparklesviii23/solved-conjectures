# A coherent extension of the tetrahedron and flag

This is a restricted result for question 3. It extends an extremal example from the [reducible theorem](https://github.com/sparklesviii23/solved-conjectures/blob/6201338c990395a531565d8432e5dacf987e242b/research/hesse-n22/workspace/try/qutrit-flagged-jung/Result.md), using its tilted pairs with new correlated complex phases. No interval atlas is required. Write $[x]=xx^*$, with no normalization.

## Statement

Let $u_i$ ($1\le i\le4$) be unit qubit vectors with $|u_i^*u_j|=r=1/\sqrt3$ on distinct indices, so $\sum_i [u_i]=2I_2$. The last identity follows by computing the trace and squared trace norm of the sum. Let $f$ be the perpendicular qutrit flag, $F=[f]$. Use coordinates $\mathbb C^2\oplus\mathbb C f$.

Within each group $i$ there may be several labels $a$, with probabilities $p_{ia}>0$, $\sum_a p_{ia}=1$, and complex numbers $z_{ia}$. Write $z_i=\sum_a p_{ia}z_{ia}$. Assume
$$
\sum_i z_i u_i=0,\qquad
\epsilon=\tfrac12\sum_{ia}p_{ia}|z_{ia}|^2\le1.
$$
This gives a qutrit POVM
$$
E_{ia}=\tfrac{p_{ia}}2[u_i+\overline{z_{ia}}f],\qquad
E_f=(1-\epsilon)F.
$$
The last label may be split arbitrarily. Splitting a label uses classical randomness after a measurement.

Use the constants
$$
d=\sqrt{1-r^2},\quad k=3+r,\quad L=2k-4/3,\quad
q=\frac{L-\sqrt{L^2-4k^2/3}}{2k^2},\quad
p=\sqrt{1-2q},\quad W=1-3q.
$$
Then $W=pd+qr=0.79845220447136\ldots$. Define
$$
s=\frac{3W}{2\sqrt q\,p(3+\sqrt3)},\qquad t=s(3+\sqrt3)/3.
$$
The following results hold.

1. With exactly one label in each group, all these POVMs are projective-simulable at $W$ when $\epsilon\le .0719$. This universal bound on the family is sharp. The case $\epsilon=0$ attains it.
2. With one label in each group the **complementary cost test** at $W$ holds through $\epsilon\le .2877$. This is an exclusion of separating contact systems, a weaker conclusion for an individual POVM. Precisely, for arbitrary costs $A_j\succeq0$ with $A_j E_j=0$ on nonzero effects, some labelled basis $R_b$ has
$$
\sum_b \big(\operatorname{tr}(A_{j_b}R_b)-q\operatorname{tr} A_{j_b}\big)\le0 .
$$
3. More generally, set
$$
C=\max_{i\ne j,\,a,b}
\left(s^2(1+r)+t^2\left(\frac1{p_{ia}}+\frac1{p_{jb}}-2\right)\right).
$$
Simulation holds if $8\epsilon C\le1$, and the cost test holds if $2\epsilon C\le1$. In particular, if one group splits equally into two labels and the rest remain single, the respective sufficient deficits are $.0279$ and $.1116$. This gives a six-ray family. When only the flag splits the unsplit thresholds in 1 and 2 apply.

Merging labels preserves the simulation. For the cost conclusion concerning splits of the flag, use any one positive flag label. Whenever $\epsilon>0$ is in the above ranges the POVM with separate flag has no nontrivial common invariant subspace. Indeed the four nonorthogonal tetrahedral directions span the plane, and the graph joining pairs of nonorthogonal full rays is connected. To see the latter, rays with nonzero $z_{ia}$ join the flag and all remaining rays have nonzero overlap with these. A common reducing subspace for rank-one projectors must contain each ray or be perpendicular to it.

## Tilted pair experiment

For $i\ne j$ set $D_{ij}=u_j^*u_i/r$ and $v=D_{ij}u_j$. Then $u_i^*v=r$ and
$$
x=(u_i+v)/\sqrt{2+2r},\qquad y=(u_i-v)/\sqrt{2-2r}
$$
are orthonormal. Choose one unordered pair uniformly, in either fixed order. Choose $a,b$ independently within those groups. For a random phase $\eta$ use the orthonormal basis
$$
(x+py)/\sqrt2+\sqrt q\,\overline\eta f,\qquad
(x-py)/\sqrt2-\sqrt q\,\overline\eta f,\qquad
\sqrt{2q}\,y-p\overline\eta f,
$$
assigning labels $ia,jb,f$ respectively. Let $o_{ij}=(x+py)/\sqrt2$. For the reverse order the second planar column equals $D_{ij}o_{ji}$, so the effective cross-block multiplier at the second label is $-D_{ij}\eta$.

By squaring and $1-kq=pd>0$ we obtain
$$
o_{ij}=A u_i+B D_{ij}u_j,\qquad
A=\tfrac12((1+r)^{-1/2}+p(1-r)^{-1/2}),\quad
B=\tfrac12((1+r)^{-1/2}-p(1-r)^{-1/2}),\qquad
A+rB=p .
$$
Indeed $(A+rB)^2=(1-q+qr+pd)/2=p^2$. The tetrahedral relation gives $\sum_{j\ne i} D_{ij}u_j=\sqrt3 u_i$. Thus
$$
\sum_{j\ne i}o_{ij}=3p u_i,\qquad
\tfrac13\sum_{j\ne i}[o_{ij}]=W[u_i]+q I_2.
$$
For the second identity the averaged projector has $u_i$ as eigenvector of eigenvalue $p^2$, and trace $1-q$.

Use parameter $\lambda=2$ for simulation and $\lambda=1$ for the cost test. Prescribe
$$
\mathbb E[\eta\mid ia,jb]=
\lambda\left[
s(z_i-\overline{D_{ij}}z_j)
+t\big(z_{ia}-z_i-\overline{D_{ij}}(z_{jb}-z_j)\big)
\right].
$$
The reverse-order prescription agrees with the effective multiplier above. Any prescribed mean in the closed unit disk is realized by a mixture of two opposite phases. In fact the conclusions hold whenever all the displayed means have modulus at most one.

Using $\sum_i z_i u_i=0$ and $\sum_{j\ne i}\overline{D_{ij}}z_j=-\sqrt3 z_i$ gives
$$
\sum_{j\ne i}o_{ij}(z_i-\overline{D_{ij}}z_j)
=[(3+\sqrt3)A+(1+\sqrt3)B]z_i u_i
=(3+\sqrt3)p z_i u_i .
$$
The $z_{jb}-z_j$ terms average to zero independently. Consequently, conditional on occurrence of $ia$, the expected column projector is
$$
T_{ia}=qI_3+W[u_i]+\tfrac{\lambda W}{2}
\big(z_{ia}u_i f^*+\overline{z_{ia}} f u_i^*\big).
$$
The unconditional probability of occurrence is $p_{ia}/2$. Summing gives the flag effect $T_f=q I_3+W F$ by completeness, since the total cross block vanishes.

For $\lambda=2$, relabel the flag as $ia$ with probability $p_{ia}|z_{ia}|^2/2$, retaining it with probability $1-\epsilon$. This adds precisely the missing $|z_{ia}|^2$ term and gives $W E_j+q\operatorname{tr}(E_j)I_3$ on every label. For $\lambda=1$, keep the flag. On the orthogonal complement of $u_i+\overline{z_{ia}}f$, the compression of $T_{ia}-q I_3$ vanishes because its quadratic form there is $W(|u_i^*h|^2+\Re(z_{ia}h^*u_i f^*h))=0$. The flag compression also vanishes. The mean shifted loss is zero, proving the test.

## Bounds for the phases

On arrays of complex numbers use the norm $\|z\|^2=\sum_{ia}p_{ia}|z_{ia}|^2=2\epsilon$. The subspace constant in each group and the four subspaces of within-group deviations are mutually orthogonal. On the first subspace the balance condition restricts the four means to $\ker U$, $U=(u_1,\ldots,u_4)$. Its orthogonal projector is $I-U^*U/2$. Therefore the squared norm of the functional $z_i-\overline{D_{ij}}z_j$ there is $2-\|u_i-D_{ij}u_j\|^2/2=1+r$. The squared norm of an individual deviation functional is $1/p_{ia}-1$, by projecting the evaluation vector off the constants. Thus the squared modulus of every prescribed phase mean is at most $\lambda^2 C\,2\epsilon$. For the numerical cutoffs one may use
$$
.06718259<q<.06718260,\quad
.57735026<r<.57735027,\quad
s<1.04954,\quad t<1.65549,
$$
by rational squaring.

## Sharpness at zero deficit

For completeness the following is the upper-bound argument of the cited reducible theorem. Let the four ordinary scores be $[u_i]+bI_3+gF$, with $b=-4/5$, $2g=1-r+d/p$, and let the flag score vanish. Write $T=2(1-2q)+2qg$. The score of any assigned basis is at most $T+2b$.

With zero or one ordinary label occurrence the bound follows from $\max(0,1+b)<T+2b$. With two occurrences of the same ordinary label use $1+g<T$. For two distinct ordinary labels use the coordinates $x,y$ of their pair and let $a,c$ denote half the total squared projections of the assigned columns onto $x,y$ respectively. They are at most $1/2$. By Cauchy–Schwarz their total score before adding $2b$ is at most
$$
(1+r)a+(1-r)c+2d\sqrt{ac}+2g(1-a-c).
$$
The concave expression equals $T$ at $(1/2,1/2-q)$, with positive derivative in $a$ and zero derivative in $c$ there. For three ordinary occurrences extend their labels to a set of three distinct ordinary labels. The mean $m$ of their three unit Bloch vectors has distance $2\sqrt2/3$ from each. Thus $((1+2\sqrt2/3)I_2+m\cdot\sigma)/2$ majorizes each of their planar projectors. Summing the score gives at most $1+2\sqrt2/3+g+3b<T+2b$. The strict scalar inequalities follow already from $.649<g<.651$ and $1.817<T<1.819$.

The noisy tetrahedron and flag at visibility $w$ have score $2(w+(1-w)/3)+2g(1-w)/3+2b$, strictly increasing and equal to the support bound at $w=W$. This proves sharpness.
