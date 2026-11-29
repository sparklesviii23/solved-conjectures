# Identifiability and sharp sampling for Lorentzian lines with sparse interferometric echoes

**Pomirleanu Vlad-Andrei**

## Abstract

A complex frequency-comb measurement can contain both molecular Lorentzian lines and coherent ghost fringes from parasitic optical paths. We study their exact separation in a calibrated additive model. With at most $K$ Lorentzian poles and $L$ echoes, $(2K+1)(2L+1)$ consecutive teeth suffice within a delay wrap interval. For unbounded delays, $M$ common-anchor grids with rationally independent delay periods suffice exactly when $L<2^{M-1}$. For clock-lattice echoes, a two-stage sparse design instead attains the optimal fixed-design counts $2K+L+1$ for known delay phases and $2K+1+\min(2L,P-1)$ for unknown active phases on a period-$P$ lattice. We give constructive reconstruction, explicit aliases and stability conditions. These results concern an additive complex field model, not arbitrary etalons or intensity-only spectra.

## 1. Calibrated model and scope

Fix a measured angular-frequency grid $\omega_n=\omega_0+n\Delta$,
with $\Delta>0$. Consider the additive complex residual
$$
Y(\omega)=c_0+\sum_{k=1}^K \frac{r_k}{\omega-p_k}
               +\sum_{j=1}^L a_j e^{i\omega\tau_j}.
$$
In the convention $e^{i\omega\tau}$, $p_k=\Omega_k-i\gamma_k$ with
$\gamma_k>0$ is a Lorentzian line with center $\Omega_k$ and
half-width $\gamma_k$; its complex residue $r_k$ is not required
to satisfy a positivity constraint. Distinct $p_k$ and distinct
delay phases within each fit are assumed; repeated terms should first
be consolidated and zero coefficients removed. The complex values
(amplitude and phase) are observed, rather than magnitude alone.
Assume all nonzero delay phases exclude one (a direct baseline is
included in $c_0$). One admissible convention is
$0<\tau_j<2\pi/\Delta$, so all $z_j=e^{i\Delta\tau_j}$ are distinct
and nontrivial. Absolute timing and normalization are calibrated.

The theorem applies to an explicitly additive model: e.g. a weak sample
susceptibility plus weak sample-bypassing parasitic paths added at field
level, neglecting products, after known baseline/response corrections.
Do not use the theorem unchanged for a Voigt profile, a multiplicative
etalon, a long echo train, or measurements of intensity alone. Exact
identification of a normalized complex model is not a claim about
instrumental accuracy. An unknown zero-delay echo is inseparable from
$c_0$, even with continuous-frequency data.

## 2. Finite identification theorem

If a model has at most $K$ poles and $L$ nonzero-delay echoes, then
$$
N=(2K+1)(2L+1)
$$
consecutive complex teeth suffice to determine its constant, poles,
residues, delays, and echo amplitudes up to relabeling. If the constant
$c_0$ is known, $N-1$ teeth suffice, unless $K=L=0$, in which case
no teeth are needed. No minimum separation or lower amplitude is needed
for exact noiseless uniqueness.

**Proof.** Subtract two matching spectra, absorb the starting frequency
into echo amplitudes, and view their rational difference as
$P(n)/Q(n)$ in the dimensionless tooth coordinate. Take $Q$ to be
the product of the distinct poles of the nonzero rational pole part,
with degree $q\le2K$. It has no real zeros. The polynomial $P$ has
degree at most $q$, or at most $q-1$ when the baseline is known.
Let $m\le2L$ count nonzero terms of the remaining echo difference.
Multiplying by $Q$ yields the sequence
$$
W_n=P(n)+\sum_{j=1}^{m} d_j Q(n)z_j^n .
$$
A sequence $n\mapsto z^nF(n)$ with $\deg F\le d$ is annihilated by
$(E-z)^{d+1}$, where $E$ shifts the index one step forward. Thus
$W$ is annihilated by
$$
(E-1)^{q+1}\prod_{j=1}^{m}(E-z_j)^{q+1},
$$
with the power of $E-1$ lowered by one for known baseline. This is
a monic recurrence of order at most $N$. Its constant term is
nonzero since every root is nonzero. If $W$ has as many consecutive
zeros as its order, the monic recurrence propagates them forward and
its nonzero constant coefficient propagates them backward.

The functions $z_j^n$ times polynomials, for distinct $z_j$, are
independent: apply the operators $E-z_i$ enough times to kill all
blocks except a fixed one; on that block each $E-z_i$, $z_i\ne z_j$,
preserves the polynomial's degree with nonzero leading multiplier
$z_j-z_i$. Here the polynomial block at $1$ is distinct from all
echo phases. Therefore every $d_j=0$ and $P=0$. Uniqueness of the
partial fractions of the rational function then gives every pole and
residue, and the delay window fixes each absolute delay. The same
argument covers empty pole and echo lists. This is a universal
sufficient sample count, not a minimal-count claim.

A finite exact solver can solve for the real and imaginary parts of
the poles, residues, $z_j$, rephased amplitudes, and baseline, with
$|z_j|=1$, distinctness, and off-real pole inequalities. Clear
denominators, which cannot vanish on the teeth. The resulting
semialgebraic feasibility system (on rephased amplitudes) has at most
one consolidated answer and can in principle be solved by real
algebraic decomposition for exact algebraic data. In practice nonlinear
fitting still needs validation and conditioning checks.

## 3. Exact aliases from periodic sampling

For a single uniform grid, replacing a delay $\tau$ by
$\tau+2\pi k/\Delta$ and its amplitude by
$a\exp(-2\pi i k\omega_0/\Delta)$ leaves every tooth unchanged.
This ambiguity is exact and survives infinite time or signal-to-noise
improvements. Delays from different echoes that fall in the same
phase class are intrinsically aggregated.

Two spacings with irrational ratio do not automatically remove this
ambiguity for multiple echoes. Even with a common anchor $\omega_0$,
take $A=2\pi/\Delta_1$, $B=2\pi/\Delta_2$, choose $\tau_0>0$,
and compare echo delay sets $\{\tau_0,\tau_0+A+B\}$ and
$\{\tau_0+A,\tau_0+B\}$, with rephased amplitudes all one, i.e.
each physical amplitude is $e^{-i\omega_0\tau}$. Their difference is
$$
e^{i(\omega-\omega_0)\tau_0}
 (1-e^{i(\omega-\omega_0)A})(1-e^{i(\omega-\omega_0)B}),
$$
which vanishes identically on both grids even though the four delays
are distinct. The ambiguity is not a violation of any prior common
unambiguous range: use a single-grid delay interval, a finer interleaved
grid, stronger matching constraints, or a sufficiently broad
nonuniform design with proof.

## 4. Uniform stability on separated compact parameter sets

When the counts are fixed and all poles, residues, amplitudes, and
delay phases are constrained to compact sets with positive separation
and nonzero lower bounds on residue and echo magnitudes, the finite
sample map above has a uniformly Lipschitz inverse modulo permutations,
in the Euclidean parameter metric with circular distance for echo phase.
The choice of principal absolute delays should stay uniformly away from
a wrap boundary to use ordinary delay distance.

Indeed a tangent perturbation has proper rational pole part with
possible double poles at the original $K$ locations, constant
baseline if varied, and an echo part of the form
$\sum_j (d_j+n f_j)z_j^n$. Clearing a denominator of degree $2K$,
these give a recurrence of order at most
$(2K+1)+L(2K+2)\le(2K+1)(2L+1)$. If the baseline is known subtract
one from each bound. The same argument proves that a tangent with
all zero teeth has identically zero rational and echo parts.
Nonzero residues and echo amplitudes identify the motion of each
pole and phase via the double poles and the coefficients $f_j$.
Thus the sample Jacobian is injective. On compact separated sets its
minimal singular value has a positive minimum by continuity. Taylor's
theorem, with a uniform higher derivative bound in local coordinates,
then gives a uniform lower Lipschitz bound for sufficiently near pairs
after permuting labels. The embedding property and compactness give
the common lower bound for distant pairs. The constant can be very
large, and this proof makes no quantitative uniform claim as poles
approach one another, echoes collide, or amplitudes vanish.

## 5. Experimental context and prior art

- [Coddington, Newbury and Swann, Dual-comb spectroscopy](https://pmc.ncbi.nlm.nih.gov/articles/PMC8201420/) describes complex normalized dual-comb readout and molecular free induction decay.
- [Sugiyama et al., Precision dual-comb spectroscopy using wavelength-converted frequency combs with low repetition rates](https://pmc.ncbi.nlm.nih.gov/articles/PMC9925804/) documents etalon fringes in measured spectra.
- [Moretti et al., Fast rate dual-comb spectrometer in the water-transparent 7.5–11.5 micrometer region](https://re.public.polimi.it/bitstream/11311/1262114/2/11311-1262114_Moretti.pdf) illustrates cepstral mitigation of experimental baseline structure and residual etalon effects.
- [Newbury, Coddington and Swann, Sensitivity of coherent dual-comb spectroscopy](https://doi.org/10.1364/oe.18.007929) distinguishes Voigt and Lorentzian line shapes and additive and multiplicative noise.

Polynomial-exponential recurrences and confluent Prony are classical.
The theorem applies them to this specifically delimited rational-plus-echo
inverse problem; no priority claim or hardware validation is made.

## 6. Sharp multigrid design for unbounded delays

Suppose there are $M\ge1$ uniform grids with common anchor $\omega_0$.
Let $A_j=2\pi/\Delta_j$ denote their delay periods and suppose the
$A_j$ are linearly independent over $\mathbb Q$. Delays are now
arbitrary positive real numbers; collisions modulo a given grid period
are allowed. Then with the same sufficient $N$ teeth on each grid,
the model is uniquely identifiable for every admissible input if and
only if $L<2^{M-1}$. This is sharp in the number of grids of this
type, not necessarily in the number of teeth per grid.

For the proof, represent the baseline as an atom at delay zero. Subtract
two fits and take the signed complex delay measure with atom weights
rephased by $e^{i\omega_0\tau}$. This difference has at most $2L+1$
atoms including the possible atom at zero. On each grid, the recurrence
argument identifies the rational pole part and each echo sum within an
$A_j$-residue class, including the class at zero; there are at most
$2L$ nonconstant echo classes. Thus every residue class has total
difference weight zero. Each $A_j$-class belongs entirely to a single
coset of the additive group $\sum_j \mathbb Z A_j$, so restrict to
one nonzero such coset. Independence of the periods identifies it with
$\mathbb Z^M$. The difference coefficients form a finitely supported
array whose sum along each coordinate line is zero.

For $M=1$ a nonzero zero-sum finitely supported sequence has at least
two entries. For $M>1$, slicing by the last coordinate, each nonzero
slice independently satisfies the first $M-1$ zero-line-sum conditions,
and at least two slices are nonzero, since the last-direction sums vanish.
Induction therefore gives at least $2^M$ nonzero atoms in a nonzero
difference. If $L<2^{M-1}$ then $2L+1<2^M$, impossible.

For sharpness choose $\tau_0>0$ and use the coefficient signs of
$$
e^{i(\omega-\omega_0)\tau_0}
 \prod_{j=1}^{M}(1-e^{i(\omega-\omega_0)A_j}).
$$
Each vanishing factor makes this difference zero on one whole grid.
Expanded delays are $\tau_0+\sum_{j\in J}A_j$, distinct by rational
independence and all positive. The even and odd subsets give the
two competing $2^{M-1}$-echo spectra, each with rephased amplitudes
all one and with any identical rational/background contributions added.
Equivalently, if a universal bound on positive distinct echo count is
$L\ge1$, $M=\lfloor\log_2 L\rfloor+2$ independent spacings suffice,
and fewer cannot work with arbitrary delays.

There is no uniform stability over unbounded delays from finitely many
grids, even in the identifiable regime. Take one echo with any fixed
nonzero rephased amplitude. Arbitrarily large shifts by integer multiples
of $A_1$ return arbitrarily close to their starting phase on all other
finitely many grids, by the simultaneous pigeonhole approximation of
the ratios $A_1/A_j$. For example divide the unit cube into $H$-sided
bins for the first $H^{M-1}+1$ multiples; the difference of two
multiples in one bin gives error $O(1/H)$. Irrationality prevents
one bounded nonzero shift from serving all $H$, so there is a sequence
of arbitrarily large such shifts. The finite data vectors can therefore
converge to each other while the delay difference diverges.


## 7. Sharp sparse sampling for clock-commensurate ghost fringes

The general rational-plus-echo theorem in Section 2 needs a product-size
number of samples. Clock-commensurate ghosts admit an exactly optimal
additive-size design. The cost is a possibly larger frequency span.

### Theorem

Use normalized angular frequencies indexed by integers $n$, with
$$
Y_n=c+R(n)+\sum_{z\in S} b_z z^n,\qquad \deg\text{(denominator of }R)\le K,
$$
where $R$ is proper, poles are simple and strictly in the lower
half-plane, $c$ and residues are complex, and $S$ excludes one.
All $z$ are $P$-th roots of unity, so actual delays lie on the
clock lattice modulo the single-grid wrap period.

- If the support $S$ is known and has $L$ elements, exactly
  $2K+L+1$ complex readings are optimal in the worst case among all
  fixed real-frequency designs.
- If $S$ is unknown but contains at most $L$ of the $P-1$
  nonconstant roots, the exact optimal count is
  $2K+1+\min(2L,P-1)$.

Both claims allow unknown complex baseline. There are no minimum
separation or minimum amplitude requirements for exact uniqueness.
Physical absolute delays require defining one wrap interval, as before.

### Constructive upper bound

Measure the $2K+1$ teeth $n=0,P,2P,\ldots,2KP$. All ghosts are
constant there, so the values are from $A(n)=R(n)+c+\sum b_z$.
Two such rational functions agreeing at those points are equal:
after clearing both denominators the difference is a polynomial
of degree at most $2K$ with $2K+1$ distinct zeros. Its proper
part recovers $R$, and its constant $A(\infty)$ recovers the
aggregated level at $n=0$.

Let $s_n=Y_n-R(n)$. The first stage has already supplied $s_0$.
For known $S$, take the $L$ additional teeth $n=1,\dots,L$
and solve the Vandermonde system on nodes $\{1\}\cup S$.
For unknown support, take the $\min(2L,P-1)$ additional teeth
$1,\dots,\min(2L,P-1)$. Two candidate residuals differ on at most
$1+\min(2L,P-1)$ phase nodes including the constant; their consecutive
measurements starting at zero determine their coefficients by the same
Vandermonde argument. A constructive solver may search the finite
phase dictionary, use ordinary Prony when enough teeth are available,
or take a discrete Fourier transform if all $P$ residues are sampled.
The two-stage design does not do iterative pole or delay hillclimbing.
No reading is counted twice: $L\le P-1$ for known support, and the
unknown-support second stage is always at most $P-1$.

### Optimality for all fixed designs

For the known support, choose $2K$ distinct allowed pole locations
and include all the $L$ known echo functions and the constant. For the
unknown support, choose $2K$ distinct allowed poles and
$\min(2L,P-1)$ distinct nonconstant phase nodes, plus the constant.
A physical delay representative of each chosen phase node is fixed
when considering arbitrary real-frequency designs. These functions are
linearly independent: evaluating at every integer index and using the
rational-plus-exponential uniqueness argument in Section 2 proves it.

Fewer sample equations than functions give a nonzero complex vector
in the null space. Its rational part splits, with opposite sign on
one side, between two functions with at most $K$ poles each. In the
unknown-support case split the echo nodes into two groups of size
at most $L$; in the known-support case both models may use the
same known support. The baseline is unconstrained. Thus the null
vector is an actual difference of two legal, distinct spectra,
proving nonidentifiability for that design. If the known support
is required to have all nonzero coefficients, add a common generic
amplitude to each known node. No lower-bound claim is made on an exact-$K$ stratification
with a prescribed pole-amplitude floor.
The argument needs the stated freedom of complex residues and
amplitudes. It does not establish a bound for adaptive designs.

### Finite perturbation bound for the known-support design

This is a deterministic local certificate, not a claim that all such
designs are well conditioned. Affinely rescale the first-stage frequency
points to convenient values $x_i$. Write the true rational fit as
$A(x)=B(x)/Q(x)$, where $Q$ is monic of degree $K$ and $B,Q$
are coprime (the actual pole count is assumed known for this
perturbation analysis). Let $y_i=A(x_i)$. The unknown coefficients of
$B$ and the lower coefficients of $Q$ solve the square system
$$
M\theta=(y_i x_i^K)_i,\qquad
M_{i,:}=(1,x_i,\dots,x_i^K,-y_i,-y_ix_i,\dots,-y_ix_i^{K-1}).
$$
The exact system is nonsingular: a homogeneous null vector gives
$B_1 Q-B Q_1$ of degree at most $2K$ vanishing at all $x_i$;
coprimality and $\deg Q_1<K$ imply both $B_1=Q_1=0$.

If $|\widehat y_i-y_i|\le\eta_1$, set
$$
U=\max_i\sum_{j=0}^{K-1}|x_i|^j,\qquad
u=\|M^{-1}\|_\infty,\qquad q_{\max}=\max_i |Q(x_i)|.
$$
When $\eta_1 Uu<1$, a Neumann series and the exact residual
$(\widehat y_i-y_i)Q(x_i)$ give
$$
\|\widehat\theta-\theta\|_\infty
\le D:=\frac{u\eta_1q_{\max}}{1-\eta_1 Uu}.
$$
For $K=0$ the first stage is simply one aggregate measurement.
A checked inverse of the measured system can likewise be used with
the reverse perturbation bound, when parameter bounds are available.

At any desired point $x$, put $A_j(x)=\sum_{m=0}^j|x|^m$
with $A_{-1}=0$. Provided $D A_{K-1}(x)<|Q(x)|$, the rational
evaluation error is at most
$$
\frac{D(A_K(x)+|A(x)| A_{K-1}(x))}
{|Q(x)|-D A_{K-1}(x)}.
$$
Subtracting the high-frequency constant (leading coefficient of the
numerator) adds at most $D$ to the error in $R$. At $n=0$ the
same measured reading used in the first stage may also be used in
the residual stage. For the known-support Vandermonde system let
$\delta=\min_{z\ne w\in S\cup\{1\}}|z-w|$. Its inverse has
maximum row sum at most $(2/\delta)^L$, since each row consists
of coefficients of the Lagrange polynomial with numerator
$\prod_{w\ne z}(t-w)$. This times the largest residual-data error
bounds the echo and baseline coefficient errors. Small phase
separation and poorly conditioned rational interpolation are thus
both visible in the certificate.

**Imperfect clock commensurability.** If the actual phases $z$ are
not exactly the presumed $P$-th roots, relative to the rational
function $A$ each stride observation $n=jP$ has an additional
error at most
$$
j\sum_z |b_z|\,|z^P-1|.
$$
This follows by telescoping $u^j-1$ for $|u|=1$.
Use the sum of this error and instrumental error as $\eta_1$
above. At the residual teeth, if the calibration uses phases
$z^{(0)}$, account for the separate modeling error
$n\sum_z |b_z|\,|z-z^{(0)}|$ before the Vandermonde fit.
Neither bound is uniform for arbitrary clock mismatch.

**Instrument tradeoff.** The first-stage index span is $2KP$,
so unnecessary precision in a common clock lattice can raise
the required bandwidth. For example $K=10,L=5$ needs only
26 readings with known common-period phases, versus a prior
unconditional upper bound of 231; this is a count, not an
assertion that the sparse design uses a smaller optical span.

Relevant experimental precedents for selecting or interleaving comb samples
include [Hsieh et al., Scientific Reports 4, 3816 (2014)](https://www.nature.com/articles/srep03816)
and [Broadband high-resolution molecular spectroscopy with interleaved
mid-infrared frequency combs (2020)](https://www.nature.com/articles/s41598-020-75704-3).
They do not establish that a given apparatus's parasitic paths are
clock-commensurate, and they are not evidence of priority for the
sample-optimality statement proved here.
