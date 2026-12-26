# Real-analytic cut loci with prescribed intrinsic edge lengths

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-wave2-imar-27-itoh-2011/report) · Proposed proof

## Abstract

A finite connected graph with positive edge lengths is considered as a candidate cut locus of a point on a closed real-analytic Riemannian surface. The construction gives the prescribed lengths as arc lengths on the locus. It permits loops, multiple edges and terminal vertices. The proof first builds a smooth neighborhood, then controls the equalities between competing minimizing branches during analytic approximation. Independent changes along the edges correct the lengths.

## Introduction

### The problem

A cut locus records where shortest paths from a point cease to minimize distance. A construction realizes a finite connected graph as such a locus on a closed real-analytic surface while preserving each prescribed edge length. The distinction between length along an edge and distance through the surface is essential.

### Method

At a vertex of the cut locus, several paths have exactly the same minimizing length. An arbitrary approximation can separate these lengths and change the graph. The construction imposes the equalities during approximation and treats the length of each edge as a separate constraint.

## Exact answers

[Itoh–Vîlcu, arXiv:1103.1759, Definitions 2.1–2.2, Theorem 2.6 and Question 2.7](https://arxiv.org/pdf/1103.1759#page=6) use compact surfaces without boundary, connected graphs and positive prescribed **arc lengths** of edges. For these conventions the proposed answers are as follows.

1. **Yes.** For every finite connected length graph, including loops, multiple edges and leaves, some closed real-analytic Riemannian surface has the required point cut locus with those arc lengths. Orientability is not prescribed.
2. **No** for an unrestricted extension to infinite graphs.
3. **No** for the literal extension requiring the cut locus itself to be the given graph in closed manifolds of any fixed dimension \(n\ge3\), even if lengths are forgotten.

This paper gives details of the analytic construction. The delicate points are stability at a terminal conjugate point, exact ties of all distance branches at vertices of high order, and preservation of the specified lengths. Density of analytic metrics by itself would not suffice.

## 1. A smooth model in a neighborhood of the graph

Suppress vertices of degree two, adding lengths along each resulting edge. They can be marked again at prescribed arc lengths afterward. For a single vertex take a round sphere, and for a circle take a round projective plane scaled to give the desired projective-line length. Otherwise all vertices have degree one or at least three. Choose a smooth thickening with one boundary component. For example thicken a spanning tree to a disk with the required attachment intervals and add the other bands successively, choosing at each step the one of the two matchings of its ends that leaves the boundary connected. This works also for a loop. The core graph consists of radial stars in vertex disks and the center lines of the bands.

On a sufficiently small neighborhood of this core the argument constructs a smooth metric \(g\) and a positive continuous prospective distance \(F\). Off the graph \(F\) is smooth with \(|dF|_g=1\). Its smooth branches have the following models. A large constant \(H\) is common to the vertices.

**Branch vertex of valence \(k\ge3\).** Use the Euclidean metric on a disk with center \(0\) and
\[
 F(X)=H+\min_{1\le i\le k} n_i\cdot X
\]
for the vertices \(n_i\) of a regular unit \(k\)-gon centered at the origin. Its ties are \(k\) straight rays. On an outgoing ray with arc parameter \(s>0\), \(F=H-s\cos(\pi/k)\). In a small strip about a positive part of the ray the two branches give
\[
 F=h(s)-|t|,\qquad h(s)=H-s\cos(\pi/k),
\]
where \(t\) is signed perpendicular distance multiplied by \(\sin(\pi/k)\).

**Leaf.** In Euclidean coordinates \((X,Y)\) near the origin use
\[
 F=H+\min_{|\theta|\le\theta_0}
 \{ X\cos\theta+Y\sin\theta+\eta(1-\cos\theta)^2\},
 \qquad 0<\theta_0<\pi/4,\quad\eta>0.                       \tag{1}
\]
Shrink the disk so minima never occur at the extreme parameter values. For \(Y\ne0\) take the sign of \(\sin\theta\) opposite to \(Y\). The minimization in \(w=1-\cos\theta\) is then of
\(X(1-w)-|Y|\sqrt{2w-w^2}+\eta w^2\), strictly convex with its minimum at \(w>0\). For \(Y=0,\ X<0\) there is one nondegenerate minimizing \(\theta=0\). For \(Y=0,\ X>0\) the two minimizing angles have \(w=X/(2\eta)\). At the origin only \(\theta=0\) minimizes, to order four. Thus the intended edge is the positive \(X\)-axis with
\[
 s=X,\qquad h(s)=H+s-s^2/(4\eta).
\]
Each nondegenerate branch has gradient \(n_\theta=(\cos\theta,\sin\theta)\) by stationarity. On a small strip along a positive segment, call the continued branches \(F_+,F_-\). Use coordinates \(s,t\) defined by \(h(s)=(F_++F_-)/2,\ t=(F_+-F_-)/2\). These are coordinates since the gradients are independent and \(h'\ne0\) there. They agree with the specified \(s\) on the edge. Again \(F=h(s)-|t|\).

**Edge interpolation.** On each edge use \(0<s<L\), where \(L\) is its required length. Choose \(h\) agreeing with the vertex prescriptions at either end (use \(L-s\) at the terminal end), identically \(H\) on a middle open interval, with \(|h'|<1\) for \(0<s<L\). This is possible by taking arbitrarily short end pieces. For instance cut off the prescribed derivative smoothly near each end, then cancel its small integral by a bounded smooth bump away from the ends and the middle, separately for both ends. In the edge strip take \(F=h(s)-|t|\) and prescribe the inverse metric in these coordinates by
\[
 g^{ss}=a(s,t),\quad g^{st}=0,\quad g^{tt}=1-h'(s)^2a(s,t).
                                                               \tag{2}
\]
Use \(a=1\) between the vertex collars. On the two overlaps the existing Euclidean metric already has form (2) by the unit lengths of the two branch differentials \(h'ds\pm dt\), since \(h'\ne0\) there. Also \(a(s,0)=1\) since \(s\) is edge arc length. Interpolate this \(a\) to 1 by a smooth cutoff **inside** the overlap. Positivity of both diagonal entries is preserved by convexity. Either identification of the sides of each strip is possible by reversing the sign of \(t\). This constructs a smooth metric across the core and realizes its specified lengths.

## 2. Completing the polar disk and verifying the cut locus

The following explains why the local prescription is actually a distance from a point. Regard each interior edge as having two copies of its points, one per incoming branch. At a vertex join copies according to the sectors of the vertex disk, one incoming ray per sector, and at a leaf join the two copies. This parameter space \(B\) is a circle, by the one-boundary thickening. Write \(e(\theta)\) for its point on the graph and \(h_B(\theta)=F(e(\theta))\). Follow the incoming ray backwards, parametrized by \(r=F\), starting from \(r=h_B(\theta)\). For small positive backward time this gives smooth polar coordinates on the complement of the graph in a collar, with
\[
                  g=dr^2+J(r,\theta)^2\,d\theta^2,\quad J>0.
                                                               \tag{3}
\]
Here and below the notation for \(\theta\) can be local until a smooth circle coordinate is chosen. The following proof establishes the assertion also where the endpoint parametrization is singular.

* On the open edge sheets the flow is the gradient of the corresponding branch. Unit gradients have geodesic integral curves and are transverse to \(t=0\) since \(g^{tt}>0\). Hence the local flow coordinates are regular up to the edge. Orthogonality in (3) follows from using \(F\) as one coordinate.
* In the \(i\)-th branch sector choose the transverse ray label \(\theta\) as the signed component perpendicular to \(n_i\). Then \(X=(r-H)n_i+\theta n_i^\perp\). This smoothly crosses the ray label of the vertex. The endpoint radius has a corner in that label, which causes no problem on the open side \(r<h_B\).
* At a leaf take the angle of (1). Put \(X_c(\theta)=2\eta(1-\cos\theta)\) and \(h_B(\theta)=H+\eta\sin^2\theta\). The chart is
\[
 (X,Y)=(X_c(\theta),0)+(r-h_B(\theta))n_\theta .              \tag{4}
\]
The right side satisfies the stationarity condition in (1). For \(r<h_B\) it gives precisely the unique minimizing angle by the sign and convexity check above, with \(\theta=0\) on the negative axis. Its transverse derivative along \(n_\theta^\perp\) is \(r-H-3\eta\sin^2\theta\), strictly negative before the endpoint and nonzero at all endpoints except \(\theta=0\). The longitudinal component of that derivative is zero. Conversely every nearby off-graph point gives just such an \(r,\theta\) by (1).

These labels have smooth transition maps with nonzero derivatives on their overlaps along open edge sheets. They give a smooth structure on \(B\). The charts describe whole sectors of a neighborhood of each core point. A uniform collar \(0<h_B-r<\epsilon\) exists by compactness. In detail, collisions at backward times tending to zero would have endpoint labels converging along a subsequence to labels over the same graph point. In the local models at that point the sectors are disjoint and each sector chart is injective. This rules out such collisions. The same models give a neighborhood of the graph by adjoining the endpoints with exactly the indicated identifications.

Identify \(B\) smoothly with the angular circle. Use the disk \(0\le r\le h_B(\theta)\) with one origin \(o\), identifying boundary points precisely when \(e\) agrees. Its graph charts are those just constructed. On the open disk extend \(J\) to a smooth positive function agreeing with the collar on a smaller collar and with \(r\) near the origin. This needs no differentiability of \(h_B\) at corners. Use a smooth cutoff on the open polar cylinder equal to one for \(0<h_B-r\le\epsilon/3\), vanishing when \(h_B-r\ge2\epsilon/3\), interpolating with \(r\). The two closed regions are disjoint in the cylinder \(0<r<h_B\). Thus the metric is smooth on a closed surface, including the graph and the Euclidean pole.

The function \(F=r\) is locally 1-Lipschitz in the metric, including on the graph by the minimum formulas with unit branch differentials, and at the pole. It follows that \(d(o,X)\ge F(X)\), and a radial path realizes equality. Each off-graph point other than \(o\) has a unique minimizing geodesic, the radial one, with nonsingular polar chart. Indeed a minimizing geodesic must be radial until its first graph point, and it cannot minimize beyond such a point. At a double or multiple tie another incoming direction would give an equally short broken path with a corner. At the leaf the unique incoming direction continues along the positive \(X\)-axis, where \(F=H+X-X^2/(4\eta)<H+X\). These checks give exactly the prescribed cut locus and enumerate **all** its incoming minimizing rays.

## 3. Stability subject to finitely many equalities

The argument works in a sufficiently small \(C^{12}\) neighborhood of this smooth metric on the fixed surface, keeping \(o\) fixed. Only smooth metrics need be considered. First specify the equalities. At each branch vertex \(v\), all the \(k\) minimizing geodesics are nonconjugate by the regular sector charts. Each continues as a geodesic from \(o\) to nearby points for nearby metrics, with smooth length branch \(D_{v,i}\), by the inverse function theorem for the exponential map. Impose
\[
                    D_{v,i}(v)=D_{v,1}(v) \quad (2\le i\le k).
                                                               \tag{5}
\]
The claim is that among metrics satisfying (5), the graph persists and all its labeled edge lengths depend continuously on the metric.

First, the usual local compactness argument for these charts is as follows. For converging metrics and endpoints, minimizing geodesics subconverge by their initial data and the geodesic equation to a minimizing geodesic of the limiting metric, since uniform metric convergence gives convergence of distances. Thus in a small neighborhood all minimizers come from neighborhoods of the listed rays. Where these are nonconjugate, the distance is the minimum of the continued length branches. A unique minimizing regular branch is not a cut point since it remains uniquely minimizing as the geodesic continues slightly. This also handles compact subsets away from the graph, using a common small normal neighborhood at \(o\). At open edges the two branches have distinct gradients, so their equality curve varies in \(C^1\) on compact subarcs. At a branch vertex (5) keeps every branch tied. Their gradients are distinct extreme points of a strictly convex polygon in the cotangent plane, still in the same cyclic order. In ordinary coordinates \(X=v+\rho u\), \(|u|=1\), subtract their common value and divide by \(\rho\). The resulting functions extend smoothly to \(\rho=0\) with values the gradient linear forms on the circle. Their lower envelope at zero switches transversely between consecutive forms at exactly \(k\) separate angles. Strict gaps elsewhere and the implicit function theorem give exactly \(k\) smoothly varying arcs, varying in \(C^1\) up to \(v\). This prevents accidental splitting of a high-order vertex.

### Verification at a leaf

Fix a small \(\delta>0\) and a section of the incident rays at time \(\rho=H-\delta\) in (4), for a small interval of angles around zero. For nearby metrics \(g'\) use the same initial directions at \(o\), normalized for \(g'\), to get points \(b_{g'}(\theta)\) at time \(\rho\). In a sufficiently small neighborhood of the leaf the distance is
\[
 \min_{\theta} f(\theta,X,Y),\qquad
 f(\theta,X,Y)=\rho+d_{g'}(b_{g'}(\theta),(X,Y)).
                                                               \tag{6}
\]
Indeed each broken path upper bounds the distance and a true minimizer passes through this section by compactness and uniqueness of the original minimizing ray at the leaf. The section and endpoints may be confined to a common convex normal neighborhood, separated by a positive distance. Hence \(f\) and its required derivatives vary continuously by the smooth geodesic equation and the inverse function theorem. The angle of a minimizer is interior, after shrinking the endpoint neighborhood. Distinct minimizing angles give distinct minimizing geodesics, since equality of path length forces smooth joining.

At the original metric and \((X,Y)=0\), the squared distance from the section is
\[
 (\delta+\eta(1-\cos\theta)^2)^2+
         \big(2\eta(1-\cos\theta)\sin\theta\big)^2.
\]
Thus \(f_\theta=f_{\theta\theta}=f_{\theta\theta\theta}=0\) and \(f_{\theta^4}=6\eta>0\) at zero. Also the spatial gradient there, as a function of angle, is \(n_\theta+O(\theta^3)\), so the spatial gradients of \(f_\theta,f_{\theta\theta}\) are linearly independent. Keep \(f_{\theta^4}>0\) on a small box.

For two critical points of equal value at \(m\pm h,\ h>0\), the following three expressions must vanish, and conversely:
\[
 A=\frac{f(m+h)-f(m-h)}{2h},\quad
 B=\frac{f'(m+h)-f'(m-h)}{2h},\quad
 C=\frac{3}{h^2}\left(\frac{f'(m+h)+f'(m-h)}2-A\right).
\]
The suppressed arguments are the spatial coordinates, and primes are angle derivatives. These are smooth even functions of \(h\) extending at zero to \(f',f'',f'''\) at \(m\), respectively, by Taylor's formula with integral remainder. Their Jacobian with respect to \((X,Y,m)\) is invertible there, by the two independent spatial gradients and the positive fourth derivative. Thus for every nearby metric there is one local solution \((X(h),Y(h),m(h))\), even in \(h\), with continuous dependence including derivatives. In the parameter \(h^2\) it is a regular \(C^1\) arc up to the endpoint. Indeed the \(B\) equation has coefficient \(f_{\theta^4}/6\) in \(h^2\) with \(m,X,Y\) fixed, and its \(m\)-derivative is zero at the solution at \(h=0\). Thus its spatial velocity with respect to \(h^2\) cannot be zero.

For \(h>0\) the two critical points are minima. Rolle gives a third critical point strictly between them since their values agree. Positivity of \(f_{\theta^4}\) excludes any further zeros of \(f'\), including multiplicities. With three distinct roots the sign of \(f'\) is negative, positive, negative, positive in succession, by the positive third divided difference of \(f'\). Thus the two outer critical points are the only global minima on this interval. At \(h=0\) the quartic minimum is unique and the point belongs to the cut locus by closedness. Conversely any degenerate interior minimum must have first three derivatives zero, hence is the endpoint just found. A unique nondegenerate minimum gives a smooth distance by the implicit function theorem, so the minimizing ray extends as a minimizing ray (the smooth unit gradient integrates to geodesics). This accounts for all cut points in the box. One can shrink the angle interval after fixing the implicit-function neighborhood because any minimizing angles tending to the original leaf must converge to zero.

Combining these neighborhoods by finite compact covers gives the claim. More explicitly take disjoint vertex disks with transverse arc exits, join corresponding exits by disjoint narrow strips along the compact remaining subarcs, and use the unique nearby equality curves there. Outside these disks and strips compactness excludes additional cut points. The resulting edges are \(C^1\)-close on finitely many pieces, with continuous lengths. The argument works on a nonorientable surface as well.

## 4. Enforcing the ties and the lengths after analytic approximation

For each edge \(e\) take a rectangle in its middle plateau where \(F=H-|t|\) and \(g=ds^2+dt^2\). Choose a smooth compactly supported \(\chi_e\) on the rectangle with \(\int\chi_e(s,0)ds=1\). In this rectangle replace
\[
           ds^2+dt^2\quad\text{by}\quad
           (1+\ell_e\chi_e(s,t))^2ds^2+dt^2
\]
for a small real parameter \(\ell_e\). The rectangles are disjoint. This keeps \(F\) and all radial paths with their lengths unchanged, since the incoming rays in these rectangles have constant \(s\). Thus the cut locus remains the same, all ties (5) hold, and the length vector is **exactly** \(L+\ell\). Denote the resulting family by \(g_\ell\).

For each equation in (5) choose a small bump \(\xi_{v,i}\) supported in the Euclidean polar cap away from the pole, intersecting only the corresponding ray among the finite list of all vertex rays. Normalize its arclength integral on that ray to one. Use the finite polynomial family
\[
             g_{\ell,d}=g_\ell+\sum_{v,i\ge2} 2d_{v,i}\xi_{v,i}g .
\]
The Jacobian of the residuals \(D_{v,i}(v)-D_{v,1}(v)\) with respect to \(d\) at \(d=0\) is the identity by the first variation of geodesic length at fixed endpoints, \(\dot D=\frac12\int \dot g(\dot\gamma,\dot\gamma)\,ds\) on a unit speed base ray. This remains true for small \(\ell\). If there are no branch vertices, no such parameters or equations are needed.

For clarity, the following supplies the analytic approximation used here. Embed the compact smooth surface smoothly into Euclidean space, fix a small closed tube with smooth nearest-point map \(\pi\), and write \(P(x)\) for the orthogonal projection onto the normal space at \(\pi(x)\). Smoothly cut off the entries of \(P(x)\) and \(s(x)=x-\pi(x)\) outside a slightly larger tube. Convolution with a narrow Gaussian gives analytic approximants arbitrarily close in every fixed finite \(C^j\) norm on the tube. For the approximated symmetric matrix take its spectral projection \(\widetilde P\) onto eigenvalues near 1. It is analytic by integrating the resolvent around the circle \(|\zeta-1|=1/2\), and is as close to \(P\) as desired. The section \(\widetilde P\widetilde s\) of its image bundle has an analytic transverse zero surface near the original one, diffeomorphic to it. Indeed on every normal fiber above \(p\) project the section back to the original normal space at \(p\), an isomorphism on the nearby image spaces. This fiber map is uniformly \(C^1\)-close to the identity on a fixed small normal ball. It has a unique nearby zero by contraction, smoothly depending on \(p\), and its transverse derivative is invertible. This proves the claimed analytic model using only smooth embedding and tubular neighborhoods. Transfer all tensors to this fixed model. Each smooth symmetric tensor is a restriction of a smooth ambient tensor by tubular pullback and cutoff, and Gaussian convolution of its entries then approximates it by analytic tensors in \(C^{12}\).

Apply this approximation to each of the finitely many coefficient tensors in the family, including the constant metric. Resulting analytic families converge uniformly in the parameters and their first derivatives in \(C^{12}\) on small closed parameter balls. They are metrics for sufficiently close approximation. The tie residuals and their parameter derivatives converge uniformly by the regular branch charts. For each sufficiently close approximation and all \(\ell\) in a fixed small closed ball of radius \(b>0\), solve (5) for \(d=d(\ell)\) continuously and uniformly close to zero. Explicitly, subtract the residual vector from \(d\). On a fixed small closed \(d\)-ball the resulting map has derivative norm less than \(1/2\) and maps the ball into itself by the identity Jacobian at the base and the small residual at zero. Its fixed point has the required properties.

The calibrated analytic graphs have labeled lengths \(L+\ell+E(\ell)\) where \(E\) is continuous and uniformly tends to zero with the approximation, by §3 and compactness of the \(\ell\)-ball. Choose the approximation so \(\sup|E|<b\). Brouwer applied to \(\ell\mapsto-E(\ell)\) on that ball gives **exactly** \(L\). The final metric is real analytic in the surface coordinates. This proves (i).

## 5. Infinite graphs and higher dimensions

For (ii), the cut locus of a point in a closed Riemannian manifold is compact, for instance by continuity of the cut time on the unit tangent sphere. An infinite graph in the usual complex topology is not compact. Its vertices are closed and discrete, and one may likewise take one midpoint from each edge if there are infinitely many edges. Even under intrinsic length conventions a ray with every edge of length one disproves the unrestricted compact-surface assertion. Adding limit points or allowing noncompact ambient manifolds changes the problem.

For (iii), \(M^n\setminus\{o\}\) deformation retracts onto the cut locus by moving out along minimizing rays to their cut times, fixing the locus. Continuity at the cut follows by compactness of the direction sphere and continuity of cut time. With \(\mathbb F_2\) coefficients the puncture preserves homology below degree \(n\), by excision and the fundamental class mapping isomorphically to the local group in degree \(n\). If a graph were the cut locus and \(n\ge3\), this gives \(H_{n-1}(M)=0\). Poincaré duality forces \(H_1(M)=0\), ruling out even a circle. If the proposed generalization uses arbitrary \((n-1)\)-complexes instead, \(S^{n-1}\) already has the opposite mismatch, first Betti number zero and \((n-1)\)-st Betti number one. Neither negative assertion purports to classify all realizable infinite sets or higher-dimensional spines.

## Verification of the construction



The inference from smooth to analytic realization by unconstrained approximation would fail at high valencies. Equations (5) keep every involved branch tied and the edge rectangles separately adjust all lengths. For an independent check of the only singular endpoint, insert (4) at \(r=H-\delta\) in (6) to recover the displayed square, the quartic coefficient \(\eta/4\) and the two independent first mixed derivatives. No genericity assumption on an unspecified smooth strip, or on its conjugate points, enters the proof.

## References and supporting material

Jin-ichi Itoh, Costin Vîlcu, *Every graph is a cut locus* (2011), [arXiv:1103.1759](https://arxiv.org/abs/1103.1759).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
