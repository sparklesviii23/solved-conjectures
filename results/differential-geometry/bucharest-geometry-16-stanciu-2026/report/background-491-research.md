**Earlier working note. The current report supersedes this material.**

# 491 — A product obstruction from positive closed currents


**Target.** [Stanciu's final question](https://arxiv.org/abs/2609.05964) concerns strict LCK on products of positive-dimensional connected compact complex spaces. The argument uses the local Kähler forms glued by positive constants as in the archived GEOMETRY-16/proof.md. Its Theorem A assumes a Kähler-resolved subvariety in *both* factors.

**Claim.** Neither factor needs a Kähler resolution. Under the local-potential convention above, a strict structure on the product is impossible. The argument below uses a positive closed current on each factor and adjusts the conformal gauge to cancel a mixed derivative after integration.

### 1. Reduction and currents

Choose in each factor a positive-dimensional irreducible compact analytic subspace of smallest possible dimension, denoted $P,Q$. Their singular sets are finite, since a positive-dimensional singular component would be a smaller choice. Work with the restrictions to $P\times Q$. On compact reduced complex spaces, smooth objects here are locally restrictions of smooth ambient objects, considered on the regular locus. In particular a local Kähler potential is locally the restriction of a smooth strictly plurisubharmonic potential in an embedding. Choose smooth positive reference Hermitian forms $h_P,h_Q$ using partitions of unity. By trivializing the positive real weight bundle, the product data give a semilocally conformal form $\Omega$ smooth and positive definite, satisfying on the regular locus
\[
 d\Omega=(\alpha+\beta)\wedge\Omega
\]
where $\alpha,\beta$ are smooth closed real one-forms from $P,Q$. Indeed the positive character on a product factors into its two restrictions. Choose smooth trivializations of their flat real lines using partitions of unity in positive local frames, and use their product as the trivialization. Relative to $h_P\oplus h_Q$ the form $\Omega$ has uniform positive lower and finite upper bounds on the regular locus by compactness, local strict positivity in embeddings, and smooth positive changes of gauge.

Each of $P,Q$ carries a nonzero positive $d$-closed current of bidimension $(1,1)$, with no mass at the singularities. Here are details for $P$. In the real normed space of smooth $(1,1)$-forms on $P$ with norm the supremum of the operator norm relative to $h_P$ on $P_{\rm reg}$, separate the linear subspace
\[
 \{(d\gamma)^{1,1}:\gamma\ \text{a smooth real one-form on }P\}
\]
from the open convex cone of forms uniformly bounded below by a positive multiple of $h_P$. They are disjoint: if $d\gamma$ tames the complex structure everywhere on $P_{\rm reg}$, its top power is strictly positive in the complex orientation. Indeed one can scale its $(2,0)+(0,2)$ part continuously to zero while retaining nondegeneracy. Pull to a compact resolution. The top power is nonnegative by continuity and positive on a dense open set, contradicting Stokes. Hahn–Banach separation therefore gives a nonzero positive functional vanishing on these exact components. Normalize it by $T_P(h_P)=1$ and extend complex linearly. On ambient charts this is an order-zero positive current of bidimension $(1,1)$, closed by construction. It has no atoms: in coordinates centered at a point take a primitive $\gamma$ of the Euclidean Kähler form vanishing linearly at the center, and multiply by a cutoff supported in radius $2\epsilon$ equal to one inside radius $\epsilon$. The differentials are uniformly bounded, tend to zero away from the point, and evaluate to the Euclidean form at that point. Closedness and bounded convergence force zero trace mass at the point. In particular this applies at all singularities. On the regular part the functional is integration of a positive Hermitian contraction of trace one against a probability measure $\mu_P=h_P\wedge T_P$. Use the analogous $T_Q,\mu_Q$ on $Q$. Pairings below use these currents, not integration against a chosen smooth top power.

### 2. A conformal normalization on one factor

Write the Hermitian matrix of $\Omega$ in product coordinates as
\[
 \begin{pmatrix} A&B^*\\ B&D\end{pmatrix}.
\]
For a continuous nonnegative $h$ on $P$ with $\int h\,d\mu_P=1$ define positive functions
\[
 f_h(y)=T_P(h(x)A(x,y)),\qquad H_h(x)=T_Q(D(x,y)/f_h(y)).
\]
In each expression only the indicated diagonal block is traced. These functions are smooth in the free variable: in local embeddings differentiate under the integral with a partition of unity in the integration variable. Uniform lower and upper bounds on $\Omega$ give bounds $0<c\le f_h,H_h\le C$ independent of $h$. The partial blocks at a singular value of the free variable are well defined by restriction to the corresponding slice, or by continuity from regular values.

The map $h\mapsto H_h^{-1}/\int H_h^{-1}d\mu_P$ is continuous for the uniform norm and its range is relatively compact by the uniform bounds and equicontinuity (use the smooth ambient coefficients of $D$ in $x$). It preserves the closed convex set of such normalized $h$, so has a fixed point by Schauder's theorem. Alternatively restrict it to the closed convex hull of its relatively compact range. The fixed point is smooth and strictly positive. Change $\Omega$ to $h\Omega$ and $\alpha$ to $\alpha+d\log h$, retaining the same letters for the new blocks and forms. Then
\[
 f(y)=T_P(A(x,y))>0,\qquad
 T_Q(D(x,y)/f(y))=C_0
\]
for a constant $C_0>0$ independent of $x$. This second identity is the reason for the normalization.

### 3. Mixed trace calculation

Locally in $Q$ write $\beta=db$ and put $\widehat\Omega=e^{-b}\Omega$, $\widehat f=e^{-b}f$. Use hats also on its blocks. Write $a=\alpha^{1,0}$, $j,k$ for $P$ indices and $u$ a constant coordinate direction on $Q_{\rm reg}$. From $d\widehat\Omega=\alpha\wedge\widehat\Omega$ one gets
\[
 \partial_u\widehat A_{j\bar k}=(\partial_j-a_j)\widehat B_{u\bar k},\qquad
 \partial_{\bar u}\widehat B_{u\bar k}=(\partial_{\bar k}-\bar a_k)\widehat D_{u\bar u}.
\]
Pair with $T_P$ and integrate by parts using $\partial T_P=\bar\partial T_P=0$. In the next equations $T_P$ on a matrix means the pairing with its $(1,1)$ form including the factor $i$. This gives
\[
 \widehat f_u=-T_P(a_j\widehat B_{u\bar k}),\quad
 \widehat f_{u\bar u}=T_P\big((a_j\bar a_k+\partial_{\bar k}a_j)\widehat D_{u\bar u}\big).
\]
Indeed the second integration by parts is just pairing $\bar\partial(a\,\widehat D_{u\bar u})$ with $T_P$. All derivatives come from smooth slice forms, so the identities on the regular locus suffice because the currents charge no singular points.

The matrix $R_{j\bar k}=\partial_{\bar k}a_j$ defines a real $(1,1)$-form with the factor $i$ because $\alpha$ is closed. In particular $T_P(R)=0$ by closedness. The argument obtains on $Q$
\[
 i\partial\bar\partial\log\widehat f
 = T_P(R\,D/f)+ S,\qquad
 S_{u\bar u}=\frac{T_P(a_j\bar a_k\,\widehat D_{u\bar u})}{\widehat f}
       -\frac{|T_P(a_j\widehat B_{u\bar k})|^2}{\widehat f^2}.
\]
The right hand side is independent of the potential $b$. Moreover $S\ge0$. In fact the positive block matrix satisfies the uniform Schur bound
$\widehat B_u^*\widehat B_u\le (1-\epsilon)\widehat D_{u\bar u}\widehat A$
for some $\epsilon>0$: subtract a small fixed fraction of its block diagonal, retaining positivity by the uniform lower and upper bounds, and apply the Schur complement. Pairing this inequality with the positive Hermitian density of $T_P$ and applying Cauchy–Schwarz, first in the density and then in its trace measure, gives
\[
 |T_P(a_j\widehat B_{u\bar k})|^2
 \le (1-\epsilon)\widehat f\, T_P(a_j\bar a_k\,\widehat D_{u\bar u}).
\]
For the measure step, the pointwise upper bound on the absolute integrand is the square root of $(1-\epsilon)$ times the product of the contracted $\widehat A$ and contracted $a_j\bar a_k\,\widehat D_{u\bar u}$, all under the same square root. Thus $S\ge\epsilon\,T_P(a_j\bar a_k D/f)$ as Hermitian forms.

### 4. Cancellation and the character

Pair the equality with $T_Q$. The left hand side integrates to zero since the local functions $\log\widehat f$ differ by constants, so their $d^c$ derivatives form a global primitive. By Fubini and the fixed point identity the first term on the right is $C_0 T_P(R)=0$. Hence
\[
 0=T_Q(S)\ \ge\ \epsilon C_0 T_P(a_j\bar a_k)\ \ge\ 0 .
\]
It follows from the Cauchy–Schwarz bound that $\widehat f_u=0$ in every direction on $Q_{\rm reg}$. Since $\widehat f$ is real, $\beta=d\log f$ there. In particular the character restricts trivially to the resolution of $Q$, by continuity of pulled-back smooth forms.

Finally use the slice argument of GEOMETRY-16/proof.md, Corollaries 2.2–2.3. On the product of a covering of the original $X$ and a compact resolution of $Q$, the Kähler gauge is globally defined. The top slice volume on that resolution is positive and constant by closedness and Stokes (equivalently, constancy of the cohomology class under homotopic inclusions). Traversing a loop in $X$ multiplies the volume by the corresponding positive character raised to $\dim Q$, so the character on all of $X$ is trivial. Interchange factors, now using a compact resolution of $P$, to get triviality on all of $Y$. This contradicts strictness.

**Audit point.** Taking a raw trace without the fixed point step leaves a derivative of the Lee form with a nonconstant weight, of uncontrolled sign. The cancellation above uses both currents and positivity on the compact singular product before taking any resolution. Degeneracy of a pulled-back metric on exceptional curves would prevent the uniform Schur estimate. The proof concerns the connected positive-dimensional factors and the smooth strictly plurisubharmonic local-potential definition specified in the earlier notes.
