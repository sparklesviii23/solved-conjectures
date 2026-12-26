# Dual defective manifolds, the coindex-four case and a new secant obstruction

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/algebraic-geometry/bucharest-b-ir-2-ionescu-2012/report) · Partial result

## Abstract

Let $X$ be a smooth nondegenerate complex projective variety of dimension $n$, cyclic Picard group and positive dual defect $k$. The proposed argument gives a quadric of the required dimension through two general points for $n-k\leq8$. The borderline case uses the geometry of ordered secants and a divisibility constraint on a family of quadratic forms. The proof leaves higher coindex unresolved.

## Introduction

### The problem

The question asks whether two general points of a projective variety lie on a large enough quadric inside it. The proposed proof covers the range where the dimension exceeds the dual defect by at most eight. A further restriction narrows the possible cases beyond that range.

### Method

The defect controls the dimension of a general contact locus. The desired conclusion also prescribes the dimension of the quadric through two points. Ordered secants retain information about this dimension that is lost by testing conic connectedness alone.

## Statement of the problem

**Problem.** [Ionescu–Russo, Conjecture 4.6](https://arxiv.org/abs/1209.2049), source §4. Let $X^n\subsetneq\mathbf P^N$ be smooth, irreducible, nondegenerate, over $\mathbf C$, with cyclic Picard group. Suppose its dual variety has codimension $k+1$, $k>0$. Put $\delta=2n+1-\dim\operatorname{Sec} X$. Must a quadric of dimension $\delta>0$ on $X$ pass through two general points of $X$?

**Result proposed here.** Yes for $n-k\le 8$, including the previously residual case $(9,1)$, and yes for $k\ge4$. For larger coindex there is also a divisibility obstruction if $\delta=k+3$. The answer in general remains open in this note. The longer geometric argument below, especially the passage from secant fibers to a family of complete intersections, merits independent review.

## 1. Reductions and external inputs

Write $a=(n-k)/2$. The usual contact-line argument gives the Fano index $i=a+k+1$ with $H=\mathcal O_X(1)$ primitive (there are lines), hence coindex $a$. The dual defective results the argument uses are as follows.

* [Ionescu–Russo, Remarks on defective Fano manifolds, Proposition 5.2](https://arxiv.org/pdf/1702.00625) gives the equivalence with $\delta=k+2$. Their Lemma 2.5 and following discussion give smoothness, irreducibility and nondegeneracy of the variety of line directions at a general point for the index range here.
* [Fedorov v4, Theorem A, Proposition C, Corollary D and §5](https://arxiv.org/pdf/2611.34498v4) give $n\le 2(N-n)$, $\delta\le6$, $k\le4$, $\delta=0\Rightarrow k\le3$, and $\delta>0\Rightarrow\delta\ge k+2$. For positive defect one can project to $N=2n+1-\delta$ with full secants, preserving smooth embedding and dual defect. These statements use the December 21 version. Thus $k=4$ is done, and the only remaining numerical pairs $(k,\delta)$ are $(1,0),(1,4),(1,5),(1,6),(2,0),(2,5),(2,6),(3,0),(3,6)$.
* For $a\le3$ the previous reduction in the archived B-IR solution uses the index classifications. The argument recalls an alternative short check. For $a=1$ the variety is a quadric and is not dual defective. Cut $k-1$ general hyperplanes for $a=2,3$ to obtain defect one, dimension $2a+1$, with the same index formula and cyclic Picard group by Lefschetz. For $a=2$ the del Pezzo list leaves the hyperplane section of $\operatorname{Gr}(2,5)$, the remaining very ample possibilities being complete intersections. For $a=3$ the Mukai list in the archived solution leaves the codimension-three linear section of the spinor tenfold or the hyperplane section of $\operatorname{Gr}(2,6)$. In either case $\delta'=3$. Here one can also use [Ionescu–Russo, Proposition 5.3 and its proof](https://arxiv.org/pdf/1702.00625) and the alternatives in the earlier classification. A general projection preserving the embedding preserves the secant defect.
* In general the section of codimension $k-1$ has $\delta'=\max(0,\delta-k+1)$. Indeed at a general pair the intersection of the affine tangent spaces has dimension $\delta$ by Terracini. It meets the vector span of the pair trivially, since neither point belongs to the projective tangent space of the other. A general section through them cuts that intersection in the asserted dimension. The incidence of sections through pairs dominates both the space of sections and the space of pairs, and the tangent spaces on the section are the intersections. The dual defect drops by one per cut while positive by the usual hyperplane-section theorem for duality. Thus for $a=4$ it suffices to treat $(n,k)=(9,1)$.

For $(9,1)$, $\delta=6$ would project to $N=13$ with $n>2(N-n)$, impossible. The argument excludes $\delta=0,5,4$ in that order.

## 2. The case $(9,1,0)$

The variety $M$ of lines through a general point, embedded by tangent directions, is a smooth nondegenerate irreducible fourfold in $\mathbf P^8$. Its secants do not fill $\mathbf P^8$ by [Fedorov, Lemma 4.2](https://arxiv.org/pdf/2611.34498v4), which uses the tangent cone to the locus of endpoints of two-line chains. Hence $M$ is a Severi variety and by [Zak's classification](https://arxiv.org/abs/math/0102042) is the Segre $\mathbf P^2\times\mathbf P^2$.

Every form of the second fundamental system of $X$ vanishes on $M$. Quadrics on the space of $3$ by $3$ matrices vanishing on rank one are the span of the cofactors, as is also seen by restriction to the Segre and counting dimensions. A coefficient matrix of rank $1,2,3$ reduces by row and column changes to a diagonal one with the corresponding number of ones. The resulting quadratic form has rank $4,6,9$, respectively. For rank two there is one pairing of a diagonal variable with a sum of two others, and two off-diagonal pairings. For rank three the diagonal block has rank three and the other three pairings are independent. None has rank $8$, contradicting the Hessian at a general conormal pair, whose kernel is the tangent line to the contact locus.

## 3. Ordered secants and the case $(9,1,5)$

Here and below take $N=2n+1-\delta$ and $\delta>0$. On $P=\operatorname{Bl}_{\Delta}(X\times X)$ use the universal rank-two subbundle $S$ of the ambient vector space spanned by the length-two subscheme. On the exceptional divisor this means the limiting tangent line. Let $J=\mathbf P_{\rm lines}(S)$ with evaluation to $\mathbf P^N$. Let $T$ be a connected component of its fiber at a general point $z$. This is smooth of dimension $\delta$ by generic smoothness. Use $p_1,p_2$ for the endpoints. Write $L$ for the pullback of $\mathcal O(1)$ from the space of directions at $z$. It is ample since each line through $z\notin X$ has only finitely many ordered length-two subschemes in $X$. On $T$ both $p_i^*H$ and $\det S^*$ equal $L$, by quotienting out the constant vector line of $z$. The exceptional divisor cuts $T$ in a smooth divisor $F$ of class $L$. Indeed the wedge of the two endpoint vectors vanishes simply along the exceptional divisor on $P$, so the class is $p_1^*H+p_2^*H-\det S^*$. Generic smoothness applied also to the exceptional family gives transversality. As $F$ is nonempty, interchange $\sigma$ preserves each component.

The quotient $\pi:T\to B=T/\sigma$ is a double covering of a smooth manifold with smooth branch, by the local reflection structure at $F$. Write $L=\pi^*h$ for the direction class. The map defined by the direction coordinates on $B$ is generically one-to-one. Indeed if a general pair admitted a third point on its secant, choose this point locally as a function of the pair. Modulo the line, its tangent space would contain the images of both endpoint tangent spaces by differentiating the linear combination. This contradicts Terracini since $N-1>n$ in the cases used. General secants are transverse at their endpoints by nondegeneracy. These statements apply to each general fiber component, since $J$ is irreducible.

The argument records the actual tangent class in $K(T)$, with $V=p_1^*TX$.
\[
 V(-L)+\sigma^*V=TT+(N+1)\mathcal O-\mathcal O(L)-\mathcal O(-L). \tag{1}
\]
Indeed the differential of the blowup has cokernel on the exceptional divisor the normal bundle to the diagonal modulo the tautological direction. Restricted to $F$ this is $V|_F-\mathcal O_F(L)$ since that direction is the normal to the exceptional divisor. Thus the correction in $K$ is $(V-\mathcal O(L))(1-\mathcal O(-L))$. The relative tangent line for $J/P$ restricts to $\mathcal O(-L)$ and the normal bundle of $T$ in $J$ is trivial of rank $N$. This proves (1).

In particular $-K_T=(k+2)L$ and $-K_B\equiv(k+3)h$ by ramification. The numerical equality on $B$ is linear since a smooth Fano manifold has torsion-free Picard group and $H^1(\mathcal O)=0$. The line bundle for the double covering is $h$, because its pullback is $\mathcal O(F)$. In the $(9,1,5)$ case $B$ is a smooth del Pezzo fivefold. By [Fujita's classification, also summarized here](https://arxiv.org/abs/2206.01549), degrees one and two contradict generation and generic injectivity of the direction system. Degrees three and four are the cubic and the intersection of two quadrics. Degree five is a hyperplane section of $\operatorname{Gr}(2,5)$. These exhaust the range in dimension five.

Here $N=14$ and [Fedorov, Lemma 1.6](https://arxiv.org/pdf/2611.34498v4) applies since $n-c=4$ and $n+k=2c$, $c=5$. The only possible intermediate primitive degree would be even strictly between four and six. Hence $H^4(X,\mathbf Q)$ and $H^6(X,\mathbf Q)$ are spanned by $H^2,H^3$ respectively, by comparison. Put $\operatorname{ch}_j(TX)=b_jH^j$ for $j=1,2,3$, so $b_1=6$. Formula (1) implies $\operatorname{ch}_2(TT)$ is proportional to $L^2$. The double-cover tangent formula differs from $\pi^*TB$ by $\mathcal O(L)-\mathcal O(2L)$ in $K$ (embed in the total space of $h$). In degree five this is impossible. Indeed $\operatorname{ch}_2(T\operatorname{Gr}(2,5))=h^2+\operatorname{ch}_2(U^*)$, where $U$ is the tautological plane. The second summand is independent of $h^2$ by the two codimension-two Schubert classes, still independent by weak Lefschetz and then by injectivity of pullback under the finite cover.

For degrees three and four the double cover is a complete intersection of multidegree $(3,2)$ in $\mathbf P^7$ or $(2,2,2)$ in $\mathbf P^8$, respectively. The branch section lifts from the ambient space by projective normality. Thus the coefficients of $\operatorname{ch}_2(TT),\operatorname{ch}_3(TT)$ are $(-5/2,-27/6)$ or $(-3/2,-15/6)$. Equating coefficients in (1) gives
\[
 2b_2-b_1+n/2=[\operatorname{ch}_2(TT)]-1,\qquad
 2b_3-b_2+b_1/2-n/6=[\operatorname{ch}_3(TT)] .
\]
For degree four $b_2=-1/2$ contradicts integrality of $c_2(TX)=(18-b_2)H^2$. For degree three $b_2=-1$ and $b_3=-7/2$. Subtract the virtual bundle $6(\mathcal O(H)-\mathcal O)-4(\mathcal O(H)+\mathcal O(-H)-2\mathcal O)$ and the rank from $TX$. The remaining character vanishes up to degree two, and its coefficient in degree three is $-7/2-1=-9/2$. Both contradictions use [Fedorov, Lemma 2.4](https://arxiv.org/pdf/2611.34498v4), which gives an integral three-cycle of degree one for $k=1,n\ge5$. Intersect it with $H$ in the first case. In the second apply Riemann–Roch on resolutions of the integral components of this cycle, with their signed integer multiplicities. All lower terms vanish, so the resulting Euler characteristic would be $-9/2$.

## 4. A geometric obstruction when $\delta=k+3$

Assume $a\ge4$ and $\delta=k+3$. Put $d=\delta$, $r=n-d-1=2a-4$, so $N=d+3+2r$. The argument shows that
\[
  2^{\lfloor(d+2)/2\rfloor}\mid 2r \tag{2}
\]
and, separately, that the case $(d,r)=(4,4)$ is impossible.

### 4a. A family of quadrics in linear spaces

In §3 the quotient $B$ has index $d$, so it is the smooth quadric $Q^d$ with $h$ the hyperplane class by Kobayashi–Ochiai. The direction coordinates give its complete embedding. A proper subsystem without base points would project to $\mathbf P^d$ with degree two or have smaller image, contradicting generic injectivity. The double cover is therefore the intersection of two quadrics in $\mathbf P^{d+2}$. The first-endpoint map to $X$ is this embedding followed by a linear inclusion. Indeed projecting the endpoint from $z$ gives the complete system on $B$, and at least one endpoint coordinate must distinguish the two sheets. They together span $H^0(T,L)=H^0(B,h)\oplus\mathbf C$.

Write $T_z$ for the embedded intersection and $\Pi_z=\langle T_z\rangle$. It contains $z$. One of its two quadrics, $Q_0$, is the cone with vertex $z$ over the direction quadric. The other, $Q_1$, has $Q_1(z)\ne0$. Let $B_i$ denote the associated polar bilinear forms. Work locally on a general analytic open set, choosing a branch of the finite cover indexing the components of general fibers. The spans $\Pi_z$ give a regular distribution of dimension $d+2$ on the ambient space there, since $z\in\Pi_z$.

For a general vector $v$ representing a tangent direction in $\Pi_z$, take $w=z+tv$ in affine lifts with $t$ small. The pencil member
\[
 Q_t=Q_0-Q_0(w)Q_1/Q_1(w)
\]
vanishes at $w$. The hyperplane polar to $w$ for $Q_t$ cuts $T_z$ in points whose lines to $w$ lie in $Q_t$. Such a line meets the other quadric in a length-two subscheme and hence gives an ordered secant to $X$ through $w$, using the tangent interpretation for coincidence. These secants are on the chosen branch for small $t$. To see this, as $t\to0$ all their limits are ordered intersections on lines from $z$ to $T_z$, and these are precisely pairs on the selected component. Properness and local separation of the smooth fiber components apply. The hyperplane section spans its hyperplane for general $v,t$, since its limit is a general direction hyperplane section of the double cover. Consequently the differential of the Grassmannian map $z\mapsto\Pi_z$ satisfies
\[
 (d\Pi)_z(v)(u)=B_0(v,u)\,\eta_z,\qquad u\in\widehat\Pi_z,\quad v\in\widehat\Pi_z/\langle z\rangle. \tag{3}
\]
Hats denote affine spans. Indeed the limiting polar is $B_0(v,\cdot)=0$ after division by $t$. The linear map on the left vanishes there. Linearity in $v$ and independence of the polars for independent directions force a common normal vector $\eta_z$.

Symmetry in (3) is exactly the vanishing of the Frobenius bracket modulo the distribution. A leaf cannot be a linear open set for general $z$. Otherwise $\Pi_w=\Pi_z$ locally for $w\in\Pi_z$. If the $T_w$ vary, there is a component of $X\cap\Pi_z$ of dimension at least $d+1$ swept by them. Secants to this component through a general such $w$ already have fibers of dimension at least $2(d+1)+1-(d+2)=d+1$ by the fiber dimension inequality, impossible on the ambient good open set. If $T_w$ is constant, its own general secant fiber in $\Pi_z$ has dimension $d-1$, whereas the selected component has dimension $d$. Here a smooth intersection of two quadrics has full secants, as one sees from the polar-hyperplane construction for a general point of its span. This proves $\eta_z\ne0$ generically.

A leaf thus lies locally in a fixed $W=\mathbf P^{d+3}$. For clarity, lift a local parametrization to a vector $f$ and write $f_{ij}\equiv b_{ij}e\bmod \langle f,f_i\rangle$, with $b$ nondegenerate by (3). Differentiating and commuting derivatives modulo $\langle f,f_i,e\rangle$ gives $b_{ij}e_k=b_{ik}e_j$ there. Since the rank exceeds one, all $e_k$ are zero in that quotient, which says that the osculating space is fixed along the leaf. Further, for a general null direction of $B_0$ the line through $z$ is an actual secant of $T_z$ and remains tangent to the distribution at all nearby points on it, using that very pair. Hence it lies on the leaf. The classical [Fubini theorem, stated as Theorem 1.1 here](https://arxiv.org/pdf/math/0509227) makes the leaf open in a smooth quadric $Q\subset W$, with $\Pi_z$ its tangent hyperplane in $W$. Nondegeneracy of the second form ensures smoothness of the ambient quadric. The null cones and their closures also show $T_z\subset Q$.

### 4b. Recovering a complete intersection in $W$

As $z$ varies locally on this leaf the union of the $T_z$ is dense in an irreducible divisor $Y$ on $Q$ contained in $X$. Indeed its closure is irreducible by the local smooth family with connected fibers. Its dimension exceeds $d$ since the spans vary, and it is smaller than $d+2$ since $z\notin X$. The claim is that $Y\cap\Pi_z$ is exactly $T_z$ for general $z$ on the leaf.

Here is a safeguard against any permutation of the secant components by monodromy. For a general $z\in Q$ the polar section $Y\cap z^\perp$ is geometrically irreducible. The incidence of $(y_1,y_2,z)$ on $Y^2\times Q$ with both polar equations has a unique component of maximal dimension. Off the diagonal its fibers over $Y^2$ are quadrics in the intersection of two hyperplanes, irreducible of dimension $d$, since restriction of the nondegenerate form loses rank at most four. The diagonal contributes dimension at most $2d+2<3d+2$. Two geometric components in the general polar section would split its fiber square over the generic point into same-component and different-component parts, contradicting uniqueness of the dominant component. General sections are also generically reduced by generic smoothness on the incidence over $Y_{\rm sm}$, where the fibers $Q\cap y^\perp$ are smooth off $z=y$. The singular locus of $Y$ cannot contain a whole general section by the dimension count for the same incidence. As $Y$ is a Cartier divisor on $Q$ there are no embedded components. This proves the claim.

The Picard group of $Q$ is generated by the hyperplane, and $\deg T_z=4$, so $Y$ is the intersection of two quadrics in $W$. Use $q_0,q_1$ for their forms. A general hyperplane section of $Y$ is smooth, since the particular section $T_z$ is smooth. Thus any singularities are isolated, $Y$ is normal, and every nonzero pencil member has rank at least $d+2$ by restriction to the smooth complete intersection $T_z$.

For nearby general $w\in W$ the unique pencil member vanishing at $w$ has polar hyperplane there cutting $Y$ in a smooth intersection of dimension $d$. At the original $z$ this is the construction with $Q$ and $\Pi_z$. All the pairs on that nearby section give a full component of the secant fiber of $X$, by the same polar construction, equality of dimensions and continuity. Thus the same $W$ is recovered near $z$ throughout $W$, because the local leaf quadrics are the nearby pencil members. The spaces $W$ form an algebraic family of dimension $2r$. Indeed $W$ was obtained algebraically from the distribution and its first derivative on the finite cover, and the general fibers of this map have dimension precisely $d+3$ by the preceding local constancy and the condition $w\in W$. The $Y$ form a family after passage to an open set and, if necessary, a finite cover, since they are components of $X\cap W$. In this last assertion a larger component containing $Y$ would give fibers of ordered secants of dimension at least $2(d+2)+1-(d+3)=d+2$ at $z$ by the same fiber dimension inequality. The universal pairs of points in these $Y$ dominate $X^2$, because they include the original general pairs giving ordered secants. This also follows from the irreducibility of $J$ and the construction over the open locus indexing its fiber components.

### 4c. A determinant rules out singularities of $Y$

Set $C=\mathbf C^{N+1}/\widehat W$, of dimension $2r$. Let $B_0'$ be the tangent space to the parameter space of $W$ at a general member, also of dimension $2r$. Its characteristic map is evaluation of the Grassmannian differential
\[
 A(w):B_0'\longrightarrow C,\quad w\in \widehat W.
\]
It is a square matrix of linear forms. Its determinant is not zero, since the total family of the $W$ is generically finite over the ambient projective space and the arguments are in characteristic zero. At a smooth point $y$ of $Y$, moving the point with $Y$ shows that the image of $A(y)$ is contained in the projection of $T_yX$ modulo $W$, of dimension at most $r$. The same rank bound holds throughout $Y$.

Consequently $\det A$ vanishes to order at least $r$ along $Y$. It is a nonzero binary form $f(q_0,q_1)$ of degree $r$ in the two quadrics. Indeed the ideal of a complete intersection has ordinary and symbolic powers equal (the successive quotients are free over the homogeneous coordinate ring), and the degree $2r$ part of the $r$-th power consists exactly of such forms.

If a general member $Y$ were singular, choose a general singular point $p$ in a component of the relative singular locus dominating the parameter space. By generic smoothness on that reduced component, the point also moves with all first-order parameter directions. But $T_pY$ has dimension at least $d+2$ and is contained in $T_pX\cap W$, so $A(p)$ has rank at most $r-1$. Thus $\det A$ vanishes to order at least $r+1$ at $p$.

To see the contradiction, work in an affine chart and take two analytic arcs in $Y$ with lifts $y(s)=p+sv+O(s^2)$ and $y'(s)=p+sv'+O(s^2)$. The tangent cone at $p$ is the quadric obtained by restricting the pencil member singular at $p$ to the tangent hyperplane of the smooth member, modulo the radial direction. Its rank is at least $d$, since restriction to a hyperplane loses at most two and the radial direction is in the kernel. Thus general tangent-cone vectors are realized by arcs (blow up the point and use smoothness over the smooth locus of the exceptional quadric). Their differences are dense in the tangent hyperplane modulo the radial direction, since the sum of two different tangent hyperplanes of this cone is full. For each of the finitely many pencil factors $q$ of $f$, the form on those differences is not identically zero by the rank bound $d+2$ before restriction. But
\[
 q(y(s)+y'(s))=-q(y(s)-y'(s))=-s^2q(v-v')+O(s^3).
\]
The product therefore has order exactly $2r$ for general $v,v'$. To use the extra order at $p$, one must also use that each matrix $A(y(s))$ has rank at most $r$ and the two matrices agree at $s=0$. The following factorization supplies the needed additional vanishing.

Use the normal bundle $\mathcal N=N_{Y/X}$, locally free of rank $r$ since $Y$ is a local complete intersection in the smooth $X$. The characteristic map for the family of $Y$ gives $B_0'\otimes\mathcal O_Y\to\mathcal N$, and projecting the normal of $Y$ in ambient space to the normal of $W$ gives $\mathcal N\to C\otimes\mathcal O_Y(1)$. Their composition is $A$ by functoriality of differentiation. This holds on the smooth open and hence everywhere. The first map is the standard first-order embedded deformation map from a flat family to $\operatorname{Hom}(I_Y/I_Y^2,\mathcal O_Y)$, so it remains defined at singular points.

Trivialize near $p$ and write $A(y)=D(y)E(y)$ with intermediate dimension $r$. By linearity
\[
 \det A(y+y')=
 \det[\,D(y)\ D(y')\,]\cdot
 \det\begin{bmatrix}E(y)\\ E(y')\end{bmatrix}.
\]
Each determinant vanishes to order at least $r$ on the two arcs by subtracting columns or rows. At least one vanishes to order at least $r+1$, since $A(p)$ has rank below $r$ and therefore $D(p)$ or $E(p)$ has rank below $r$. This contradicts order $2r$. The general $Y$ is smooth.

At every $y\in Y$ the order of $\det A$ is now exactly $r$ since the two quadrics have independent differentials. Hence $A(y)$ has rank exactly $r$, and its image $D_y$ is the projection of $T_yX$ modulo $W$. In particular $T_yX\cap W=T_yY$ and the family of $Y$ evaluates submersively to $X$ at a general member, with parameter tangent space $\ker A(y)$ for members through $y$.

### 4d. Clifford divisibility

Choose a general $z\in W$ with $A(z)$ invertible and identify source and target by this matrix. Write $q_0$ for the pencil member through $z$, with $q_1(z)\ne0$. Let $E$ be the common polar space of $z$ for the pencil, of vector dimension $d+2$. If $u\in E$ satisfies $q_0(u)=0$ and $q_1(u)=-q_1(z)$ then $z\pm u$ lie over $Y$. Thus $I\pm A(u)$ both have rank $r$ and sum to $2I$. It follows that $A(u)^2=I$. Homogenizing and using the irreducible nondegenerate quadric $q_0|_E$ gives a constant matrix $R$ with
\[
 A(u)^2=-q_1(u)I/q_1(z)+q_0(u)R,\qquad u\in E.
\]
It commutes with every $A(u)$ there, first where $q_0(u)\ne0$ and then everywhere.

For every eigenvalue $\lambda$ of $R$, the quadratic form $-q_1/q_1(z)+\lambda q_0$ is proportional to a factor of the fixed binary form $f(q_0,q_1)$. Indeed take determinants on $E$ in the preceding formula. The two restricted quadrics are algebraically independent, by independence and homogeneity of equal degree, so the resulting polynomial identity holds in two indeterminates. Each of the finitely many fixed pencil factors restricts nondegenerately to $E$ for general $z$. To check this, put the smooth complete-intersection pencil into simultaneous diagonal form with distinct eigenvalues, the elementary smooth-pencil criterion (a repeated eigenvalue gives an isotropic eigenvector and hence a singular point). For a nonsingular factor take $z$ supported in two eigendirections so $E$ omits exactly these coordinates. For a singular factor take one of them to be its unique null direction. This verifies the open nondegeneracy condition for each factor.

Filter the $2r$-dimensional representation by generalized eigenspaces and the kernels of powers of $R-\lambda I$. On each successive quotient $A(u)^2$ is the corresponding nondegenerate scalar quadratic form. Each quotient therefore has dimension divisible by $2^{\lfloor(d+2)/2\rfloor}$. Explicitly choose orthogonal unit generators in pairs with matrices $e_j$ squaring to the identity and anticommuting. The commuting involutions $\sqrt{-1}e_{2j-1}e_{2j}$ split the space into simultaneous eigenspaces and $e_{2j-1}$ flips exactly the $j$-th sign. This proves (2). In particular $a$ odd is impossible for $d\ge4$ in this case, and $d=6$ requires $a\equiv2\bmod4$.

### 4e. Excluding $d=r=4$

Now $W=\mathbf P^7$. With $2r=8$, there is only one nonzero quotient in the filtration above. Thus $R$ is scalar, $f$ is a fourth power up to scale, and for a fixed pencil factor $q$ one has $\det A=\mathrm{const}\,q^4$. On the polar hyperplane $\langle z,E\rangle$ the normalized matrices satisfy
\[
 A(u)^2=-q(u)I/q(z)\quad(u\in E).
\]
Consequently $A$ has rank four at a general point of $q=0$ on this hyperplane. Indeed write the point as $z+u$ with $A(u)^2=I$, and use an anticommuting invertible generator to exchange its two eigenspaces. Varying $z$ gives infinitely many distinct hyperplanes (the hyperplane contains $z$), whose irreducible sections of $q=0$ are dense in it. The adjugate of $A$ is therefore divisible by $q^3$, by the rank bound on that hypersurface or elementary divisors at its generic point. It follows that a linear matrix factorization
\[
 A(w)B(w)=B(w)A(w)=q(w)I
\]
on all of $\widehat W$, undoing the normalization if needed.

At $y\in Y$ the quadric $q=0$ is smooth. Choose a null vector $y'$ paired with $y$ so that $q(y+y')=1$, and normalize $A(y+y')=B(y+y')=I$. Polarizing the factorization gives $A(y)$ and $A(y')$ complementary projections, and $B(y)=A(y')$. On the six-dimensional space $U$ orthogonal to the pair one has $B(u)=-A(u)$, $A(u)^2=-q(u)I$, and $A(u)$ exchanges the two four-dimensional projected spaces. In particular the derivative of the map $y\mapsto D_y$ on the smooth quadric is the block
\[
 \Phi(u):D_y\to C/D_y
\]
of $A(u)$ starting in $D_y$. Indeed $D_y=\operatorname{im}A(y)$ there, and one differentiates the images of constant vectors in $D_y$.

For nonnull $u$ the block is invertible. For null $u$ outside the radical its rank is two. The full matrix squares to zero and has rank four by anticommuting it with a generator paired nontrivially with $u$ (the anticommutator is invertible). An invertible generator perpendicular to $u$ interchanges the blocks and equalizes their ranks. This works since $q|_U$ has rank at least five. The radical, if present, has vector dimension one. In particular for general $\lambda\in(C/D_y)^*$ the linear map
\[
 U\to D_y^*,\qquad u\mapsto\lambda\Phi(u)
\]
has kernel of dimension at least three. In fact its kernel has dimension at least two by sizes, hence contains nonradical directions, necessarily null. The incidence over nonradical null projective $u$ has dimension $4+1=5$ (a projective line of annihilators), mapping onto $\mathbf P^3$ of $\lambda$. Its general fiber has dimension two, as claimed. By closedness of the rank bound the conclusion holds for all $\lambda$. Restricting to the five-dimensional $T_yY\subset U$ still leaves kernel dimension at least two.

The lines in the varying $Y$ through a general $y$ sweep a dense set in the fourfold $M$ of line directions on $X$. To check the differential, start at a general $Y$ and $y$. Directions in $Y$ are the intersection of two quadrics in $\mathbf P(T_yY)=\mathbf P^4$, smooth of dimension two for a general direction. This follows also from generic smoothness of the universal lines of a smooth intersection of two quadrics, or from the pencil on $T_yY$. For the latter, use diagonal equations $\sum x_j^2,\sum c_jx_j^2$ with distinct $c_j$. At a point supported on three coordinates with nonzero entries solving the two equations the tangent space modulo the point is exactly the five complementary coordinates, so the induced intersection is smooth there and hence at a general point. The family of directions therefore varies submersively over the space of $Y$ through $y$ at such a point. For a line direction $v$ the motion modulo $W$ from the parameter directions in $\ker A(y)$ is $A(v)\ker A(y)$. This follows by differentiating the moving subspace while keeping $y$ fixed. It is the other block, of rank two for a general such null $v$. These two independent transverse motions together with the two within $Y$ prove dominance, since $M$ is smooth irreducible of dimension four.

A general conormal pair of $X$ has Hessian of rank eight with kernel the tangent to its contact line. Such directions are dense in $M$ at a general $y$. Indeed [the source, Proposition 3.2](https://arxiv.org/pdf/1209.2049) applies as $k=1\ge n-2c+2=-1$ in the projected embedding. Its component is all of the irreducible $M$, and general directions admit smooth dual contacts. It is possible to thus take such a hyperplane $\mathcal H$ and a $Y$ with its kernel direction $v$ smooth in the two-quadric direction intersection. The restriction of the Hessian to $T_yY$ is the pencil combination given by the tangent hyperplane $\mathcal H|_W$. Its radical contains $v$. Independence of the two gradients at $v$ forces both coefficients zero. Hence $\mathcal H$ contains $W$, so it is given by some $\lambda\in(C/D_y)^*$.

The mixed block of its Hessian on $T_yY\times(T_yX/T_yY)$ is exactly $(u,b)\mapsto\lambda\Phi(u)b$, using $T_yX/T_yY\simeq D_y$ in affine tangent coordinates. This follows by differentiating a tangent vector field of $X$ along $Y$ and projecting modulo $W$ and $D_y$. The block on $T_yY\times T_yY$ is zero. It suffices to proved that the mixed block has left kernel dimension at least two. This contradicts Hessian corank one and finishes the exclusion.

## 5. Scope of the reduction

The three exclusions in Sections 2–4 give $\delta=3$ for $(9,1)$, hence the desired result for $a=4$ by §1. The proof uses the actual secant fibers and their involution. Conic-connectedness alone, the earlier proposed tangent test, would not have excluded $\delta=4,5$.

For arbitrary $a\ge5$ the full conjecture is unresolved here. The remaining search can be made at $k=1$ by the section argument, with $\delta=0,4,5,6$. In the $\delta=4$ branch (2) requires $a$ even. The step using an eight-dimensional Clifford representation in §4e does not work for several summands, since a generic functional on a sum need not have a large common annihilator. A remaining problem is to examine that mixed Hessian for multiple summands, and separately to classify the possible smooth line-direction varieties with deficient secants when $\delta=0$.

The argument uses the cited classification results and the displayed calculations. See Conjecture 4.6 in the original article and the low-index reductions in the earlier edition. The crucial rank and divisibility claims use only the displayed matrix identities. In particular the singular-member argument uses both factors of the characteristic map. Counting just the order of its determinant at a singular point would give an insufficient estimate.

## References and supporting material

Paltin Ionescu, Francesco Russo, *On dual defective manifolds* (2012), [arXiv:1209.2049](https://arxiv.org/abs/1209.2049).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
