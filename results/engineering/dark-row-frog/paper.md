# The exact fixed-layout sample threshold for dark-row SHG FROG

**Pomirleanu Vlad-Andrei**

## Abstract

We consider an exact aperiodic second-harmonic-generation frequency-resolved optical gating (SHG FROG) model on a known window of $N\ge 5$ complex samples. The undelayed intensity slice is unavailable. We prove that the exact minimum number of scalar intensity readings in a fixed layout for almost-everywhere identifiability is $2N$. A layout with $2N-3$ readings at delay one and three generic fixed frequencies at delay two attains the minimum. The result is modulo global phase, alternating sign, and conjugate reflection, and also time shift when no window origin is specified. The upper bound uses a root-flip obstruction. The lower bound is a parity argument on a projective variety of nonlinear amplitudes and quotients by the full symmetry group. Neither adaptive layouts nor uniform noise stability are covered.

## 1. Model and statement

Let $x=(x_0,\ldots,x_{N-1})\in\mathbb C^N$ be a zero-padded pulse, and write
$$
Q_m(x;z)=\sum_{j=0}^{N-1-m}x_jx_{j+m}z^j,qquad |z|=1.
$$
The reading at delay $m$ and frequency $z$ is $|Q_m(x;z)|^2$. A *fixed* layout is a prescribed finite list of pairs $(m,z)$ independent of the pulse and previous readings. Only positive delays may be used in the construction. For the impossibility result one may even allow delay zero. The exact symmetries are multiplication by a global unit phase, alternating signs $x_j\mapsto(-1)^jx_j$, and conjugate reversal $x_j\mapsto\overline{x}_{N-1-j}$. These leave individual frequency labels unchanged.

**Theorem.** For $N\ge5$, there is a fixed layout of $2N$ scalar readings at delays one and two that identifies almost every pulse in this model up to the stated symmetries. Every fixed layout of at most $2N-1$ scalar readings fails to identify almost every pulse, even when alternative pulses are required to have full support. The sufficient layouts may be chosen independently of the pulse: after fixing any $2N-3$ distinct frequencies at delay one, almost every fixed triple at delay two works for almost every pulse.

Here and throughout, "almost every" refers to ordinary real Lebesgue null sets in the pulse coordinates or the frequency torus, respectively. The theorem does not treat extended unknown support windows, noisy thresholds, cyclic signals or adaptive frequency choices.

## 2. Proof of sufficiency
The proof first uses two complex autocorrelations of the second slice, then reduces the actual second-slice acquisition to just three real intensities. The first slice has Fourier degree $N-2$ and is reconstructed by interpolation from $2N-3$ distinct frequencies.

### 2.1 Coordinates for the first gate

Set $K=N-1$, $D=K-1=N-2$, and $g_j=x_jx_{j+1}$ for $0\le j\le D$. The coordinate
change $x\leftrightarrow(x_0,g)$ is smooth and invertible on nonzero entries, by
recursion. For $G(z)=\sum_j g_j z^j$, knowing $|G|$ on the unit circle gives,
generically, its spectral factors by independently replacing each root
$r$ by $1/\overline{r}$, and multiplying by one harmless global unimodular
constant. Indeed on the circle $|z-r|=|1-\overline{r}z|$, while the
intensity specifies $G(z)G^\#(z)$, where $G^\#(z)=z^D\overline{G(1/\overline z)}$.
All roots are simple, nonzero, off the unit circle, and noncoincident
with reciprocals of other roots outside a null set. The unchanged and
fully flipped factor are the genuine signal symmetries: fully flipping
g is precisely conjugate reversal of x up to phase. All factor
coefficients can be taken nonzero generically, since each one is a
nonzero algebraic function of root parameters (for instance any choice
of positive real roots yields nonzero coefficients).

### 2.2 The extreme delay-2 coefficient eliminates all partial root flips

The extreme delay-2 lag is $L=K-2=N-3$, whose autocorrelation is
$$
A=x_0x_2\overline{x_{K-2}x_K}.
$$
If N is even, $|A|$ is independent of $x_0$ in gate coordinates; if N is
odd, $\arg A$ is independent of $x_0$. These invariants are respectively
the modulus or phase of the Laurent monomial $\prod_j g_j^{e_j}$.
To compute e, use
$$
x_{2b}=x_0\prod_{i<b}\frac{g_{2i+1}}{g_{2i}},\qquad x_{2b+1}=\frac{g_{2b}}{x_0}\prod_{i<b}\frac{g_{2i}}{g_{2i+1}}.
$$
For $N=2v+2$ (even; $v\ge2$), $e=(1,-1,2,-2,\ldots,-2,2,-1,1)$,
with alternating interior and total $E=2$. At $v=2$ this is
$(1,-1,2,-1,1)$. For $N=2v+1$ (odd; $v\ge2$), $e=(1,-1,2,-2,\ldots,2,-2,1,-1)$,
with alternating middle pairs and total $E=0$. At $v=2$ this is
$(1,-1,1,-1)$.

Define the prefix weights $L_i=\sum_{j=0}^{D-i} e_j$ for $i=1,\ldots,D$
(the lag L above is not an $L_i$). In both cases the first and last $L_i$
are 1; every interior $L_i$ is either 0 or 2. This single rank pattern
sets the generic issue for all N.

Fix any nonempty proper set S of root labels to flip. We show that
its candidate Laurent monomial cannot preserve the invariant identically.
Test roots $r_i=\epsilon^{a_i}\exp(i\theta_i)$ with $0<\epsilon<1$ and all $a_i$ positive
and distinct. Relabel in increasing $a_i$ order for this test. The
coefficient of $z^j$ is dominated as $\epsilon\to0$ by choosing the $D-j$ roots
with the smallest exponents. Its power of $\epsilon$ is the sum of those
exponents, and its leading phase is the sum of their root phases
plus the usual alternating sign from the products. After flips the
exponents are negated for selected roots; selected roots thus appear
first in reverse rank order. The prefactor from replacements
$(z-r_i)\mapsto (1-\overline{r_i}z)$ is $\prod_{i\in S}(-\overline{r_i})$.

For even N, the coefficient of $a_i$ in the exponent of the invariant
was $L_i$ and becomes $L_k$ for unflipped roots or $E-L_k=2-L_k$ for
flipped roots, where k is its new rank. For odd N, the coefficient
of $\theta_i$ in the invariant phase was $L_i$ and becomes $L_k$ for *all*
roots, because the prefactor has total exponent $E=0$ and a reciprocal
conjugate root has the original phase. In either case, an $L_i=1$
disagrees with a new rank at which $L_k$ is not 1, and vice versa.

If S is a singleton, choose its root originally at an interior rank,
so its new rank 1 causes disagreement. If $|S|\ge2$, choose two selected
roots at the smallest and largest original ranks. The originally
smallest root now has rank $|S|$, which is interior since S is proper.
Again there is disagreement. In the modulus analysis choose $a_i$ in
this rank chamber off the resulting nonzero linear equation. In the
phase analysis choose $\theta_i$ off the nontrivial phase equation (also
avoid equality up to sign). Therefore the respective modulus or
phase fails for sufficiently small positive $\epsilon$.

For every S this rules out an algebraically unavoidable coincidence:
squared modulus equality or zero imaginary part of the compared
monomial ratio is polynomial after clearing denominators in real and
imaginary root coordinates, and the witness shows it is not the
zero polynomial. There are only finitely many S. These exceptional
sets are null in root coordinates and in gate coefficient coordinates,
because the root-to-coefficient map is locally Lipschitz and has the
same real dimension (include arbitrary nonzero complex leading
coefficient). The $x_0$ coordinate adds a harmless independent factor.
Thus no partial root flip can pass the extreme measured coefficient
generically.

### 2.3 The next extreme delay-2 coefficient fixes the remaining scale and phase

After global phase and possible conjugate reversal, take the candidate's
delay-1 gate to be exactly g. Its relative ratios to x are then
$r_j=t^{(-1)^j}$ for a nonzero $t$. Put $u=|t|^4$ and $v=(t/\overline t)^2$.
Under this replacement, each delay-2 autocorrelation summand at an
even lag and starting index j is multiplied by u for even j, $u^{-1}$
for odd j; at an odd lag the corresponding factors are v and $v^{-1}$.

The extreme lag has just one term starting at $j=0$: it fixes $v=1$
when N is even, and $u=1$ when N is odd. The next lag has two terms C,D
starting at $j=0,1$. If the remaining parameter is p (u or v), equality
reads $Cp+D/p=C+D$, whence $p=1$ or $p=D/C$. For even $N$, $p=u>0$,
while $D/C$ is generically nonreal. For odd $N$, $|p|=|v|=1$ but
$|D/C|$ is generically not 1. These generic assertions follow by
varying $x_0$, which occurs in C but not D since the next lag is
positive for $N\ge5$. Hence $u=v=1$. Consequently t has unit modulus and
phase a multiple of $\pi/2$, giving only global phase or alternating
sign.

### 2.4 Local stability of this measurement scheme

On the generic region impose a local gauge fixing the phase of $g_0$.
If a first-variation $\delta G$ gives zero variation of the whole delay-1
intensity, then
$$
\delta G\,G^\# + G\,\delta G^\#=0.
$$
Because G and $G^\#$ are coprime, G divides $\delta G$. Degree bounds imply
$\delta G=\lambda G$, with $\lambda$ purely imaginary; the gauge kills it.
The only remaining infinitesimal variation is in $x_0$ (the parameter t).
The extreme lag first variation fixes the phase or modulus coordinate
of t, just as above. The next lag first variation in the other
coordinate is proportional to $C-D$, nonzero generically by the same
conditions. Thus the real derivative has full column rank on the
phase slice. Selecting a nonsingular output minor and applying the
ordinary inverse function theorem gives a locally Lipschitz inverse
on each branch modulo the finite symmetries. This is local, not a
uniform conditioning statement near degeneracies.

### 2.5 Raw scalar readings and the complete-first-slice scheme

In fact a generic *fixed choice of just three* spectral frequencies at
delay 2 suffices for almost every pulse. Thus $2N-3$ samples at delay 1
and three at delay 2 give a total of $2N$ real intensity readings, rather
than needing to interpolate the entire second row. Frequency triples
can be drawn at random with an absolutely continuous distribution in
this mathematical model. This argument does not provide a specific
preselected triple that works for every generic pulse.

To see this, fix a pulse in the generic set above and normalize the
first-gate phase. There are finitely many first-gate root-flip candidates.
With any such gate fixed, its possible pulses are coordinatized by
one nonzero complex initial sample, i.e. a real two-dimensional
semialgebraic set. Remove all pulses equivalent to the true one.
Every remaining candidate differs in its *full* delay-2 Laurent
intensity polynomial by the theorem above. Such a nonzero polynomial
has only finitely many zeros on the unit circle. For any fixed
candidate, the triples of second-row frequencies at which it survives
are therefore finite. The incidence of candidates and their surviving
triples is a real semialgebraic set of dimension at most two by the
finite-fiber dimension property; the projected bad triples are null
in the three-dimensional torus. The exceptional sets have measurable
sections (indeed semialgebraic geometry is applicable using the
polynomial measurement equations and fixed real/imaginary parts).
Fubini now gives almost every fixed triple for almost every x.
Simultaneously, local full-rank inversion holds generically: after
linearizing the full first row and removing global phase, the remaining
directions projectivize to a dimension-one circle. No nonzero such
direction has identically zero second-row derivative by the preceding
full-rank proof. The same finite-frequency-root incidence argument
excludes rank-deficient triples, and the inverse function theorem
again gives local Lipschitz recovery.

Two scalar samples on delay 2, by contrast, do not generically suffice
even after supplying the entire first row. Stay within the true
first-gate candidate, so the remaining degrees of freedom are
$(u,v)\in(0,\infty)\times S^1$, $u=|t|^4$ and $v=(t/\overline t)^2$.
Distinct $(u,v)$ represent inequivalent pulses in this gate family:
global phase and alternating sign preserving g have t a fourth root of
unity, and conjugate reversal cannot preserve g up to phase generically.
At any fixed frequency, the second-row intensity has the form
$$
Au+B/u+2\operatorname{Re}(Cv),
$$
where A and B are the squared Fourier magnitudes of the even and odd
parts of the second gate, respectively. Both are positive generically
at either of the chosen frequencies, by the fact that each gate part
is a nonzero polynomial in the underlying complex samples. The first
intensity is proper on the cylinder: at both ends of the u-axis it
tends uniformly to infinity. Its critical values form a finite set,
as follows directly by differentiating in u and the phase of v
(when $C=0$, the critical circle still has just one critical value).
A regular level thus consists of compact one-dimensional manifolds,
each a circle. If the second intensity has nonzero tangential
derivative at the true point on that circle, its value is crossed
there and must be crossed at another point on returning around the
circle. If the two-intensity Jacobian vanishes identically as a
function of $(u,v)$, the second intensity is constant on every regular
level component, again leaving ambiguity. Otherwise that analytic
Jacobian has null zero set, so the crossing argument applies almost
everywhere. This applies for all first gates with $A,B>0$ and generic
non-palindromic phase. It proves that three delay-2 samples are
necessary and sufficient generically with a complete first slice;
it does not claim optimality over all allocations of partially sampled
delays. The underlying continuous state modulo global phase has
$2N-1$ real parameters, a general lower bound on the number of scalar
measurements for analytic generic local identification.

## 3. Proof of necessity for arbitrary fixed layouts

The dimensional lower bound alone would permit $2N-1$ readings. We rule out that endpoint by working first with normalized intensities and then restoring the radial coordinate. The argument covers every fixed layout, not only layouts that measure the first slice completely.

### 3.1 Projective amplitude map

Put $d=N-1$ and normalize nonzero complex vectors in $\mathbb{CP}^d$. Let $U_0$ be the open locus of full-support x on which the vector $q=(q_1,\ldots,q_M)$ is nonzero; if all measured forms vanish identically there is nothing to prove. Since $U_0$ is the complement of proper complex algebraic sets, it is connected and full measure. The projective amplitude map $f([x])=[q(x)]$ is regular there. Let Y be its complex projective Zariski image closure, irreducible and compact. On Y put $h([a])=(|a_j|^2/\sum_i|a_i|^2)_j$ in the real affine hyperplane of vectors of sum one. h is smooth on the smooth locus and semialgebraic everywhere.

If $h\circ f$ has maximum real rank strictly less than $2d$, the constant-rank theorem gives positive-dimensional fibers on its full-measure maximum-rank locus; the finite projective symmetry group cannot remove them. This handles $M<2N-1$ and all rank-degenerate layouts. Otherwise $M=2N-1$, the target dimension is $2d$, and Y has complex dimension d.

### 3.2 Quotient by the whole physical symmetry group

For conjugate reversal $R(x)_j=\overline{x_{N-1-j}}$, direct reindexing gives $q_j(Rx)=z_j^{N-1-m_j}\overline{q_j(x)}$; negative delays have the same identity or can be reduced to positive delays by unit phase. Thus R induces an antiholomorphic involution $\tau$ on Y. Alternating sign of the pulse induces the holomorphic involution $\sigma$, multiplication of the j-th amplitude by $(-1)^{m_j}$. The two commute projectively (their ambient amplitude actions commute, since the latter diagonal signs are real). Both preserve h and the full-support pulse domain. Work with their effective finite group G on Y, discarding transformations acting identically there. Omitting $\sigma$ would not suffice: two orbits counted modulo reversal alone might be related by alternating sign.

Choose a nonempty Zariski open subset U of the smooth locus of Y contained in $f(U_0)$, using Chevalley's theorem and constructibility of this dense image. Intersect its translates under the finite group so U is invariant; antiholomorphic projective maps also send complex algebraic closed subsets to complex algebraic closed subsets. Remove additionally the fixed points of every nonidentity element of G. The remaining open subset W is free and invariant. Its complement B is compact semialgebraic, of real dimension at most $2d-2$. Indeed the complex algebraic complement of U has at least complex codimension one. The fixed locus of a nonidentity holomorphic action on the irreducible Y is also a proper complex algebraic subset. For any antiholomorphic involution, on the smooth locus its fixed set is a real d-dimensional submanifold where nonempty: choose an invariant Riemannian metric and use the exponential chart, where the fixed tangent is the real form of the complex tangent. Its singular fixed points were already removed. Here $d\ge2$. B is closed since it is the union of a projective algebraic complement and finitely many globally closed fixed sets.

### 3.3 A parity obstruction at $2N-1$

Remove the compact set $h(B)$ of codimension at least two from the affine target, leaving V. The quotient map $H:h^{-1}(V)/G\to V$ is smooth and proper: it is a map from a free finite quotient of a smooth manifold, and compact target subsets have compact inverse images in the compact space Y entirely avoiding B. Let y in V be a regular value of H. A generic ray from y avoids $h(B)$, because its direction set from y has real dimension at most $2d-2$, less than that of the sphere. Apply Sard to the direction map on the quotient away from the fiber of y; almost every direction makes the ray transverse away from y. Regularity at y ensures transversality there too. Terminate the ray outside the compact full image $h(Y)$. The preimage is a compact smooth one-dimensional manifold with boundary exactly the finite fiber over y. Thus the number of inequivalent amplitude orbits in that fiber is even. Any such value from a pulse therefore has at least two.

For almost every source pulse, its normalized intensity value avoids $h(B)$ and the critical values of H, since both target exceptions are Lebesgue null and $h\circ f$ is locally a diffeomorphism at full-rank source points. Each counted amplitude orbit lifts to an actual full-support pulse by $W\subset f(U_0)$. Distinct amplitude orbits imply inequivalent pulses by equivariance under each allowed symmetry. A competing pulse x' with the same normalized intensities is rescaled by $(\sum_j|q_j(x)|^2/\sum_j|q_j(x')|^2)^{1/4}$ to give identical raw readings; the same rescaling applies in the rank-deficient case. The radial coordinate restores the almost-everywhere statement for the original complex pulse space.

## 4. Small windows, exceptional signals, and reproducibility

Our $N\ge5$ theorem is not an everywhere-recovery statement. If only the two endpoints are nonzero, the endpoint values $(1,2)$ and $(1,2i)$ agree at every positive delay and differ at delay zero. At span four even full-support signals generically have an additional ambiguity without delay zero, from alternating even/odd amplitude rescaling; at span three the middle sample's phase is unobserved. See [the small-span proof and examples](PROOF.md). The analytic generic inverse is locally Lipschitz at regular points, not uniformly stable toward the exceptional set.

Python replays check Gaussian-rational examples, exact exponent and root-rank separation, and the amplitude symmetries. The Lean source is limited to finite algebraic support lemmas; the complex-algebraic, semialgebraic, and topological parts above are not formalized.

## References

1. D. J. Kane and R. Trebino, [Characterization of arbitrary femtosecond pulses using frequency-resolved optical gating](https://frog.gatech.edu/Pubs/Trebino-FROG-JOSAA10-1993.pdf), *Journal of the Optical Society of America B* 10 (1993).
2. T. Bendory, P. Sidorenko, and Y. C. Eldar, [On the Uniqueness of FROG Methods](https://arxiv.org/abs/1701.02831), *IEEE Signal Processing Letters* 24 (2017).
3. T. Bendory, D. Edidin, and Y. C. Eldar, [On Signal Reconstruction from FROG Measurements](https://arxiv.org/abs/1706.08494), *Applied and Computational Harmonic Analysis* 48 (2020). It treats a periodic bandlimited model, distinct from the aperiodic layout considered here.
4. Z. Xu, [The Minimum Number of Measurements for Almost-Everywhere Complex Phase Retrieval](https://arxiv.org/html/2608.15003v3#S3), Section 3, is a close antecedent of the parity method in ordinary linear phase retrieval. In the nonlinear FROG setting the projective amplitude image handles the common base locus and the quotient must include both alternating sign and reversal.

No claim of publication priority is made.
