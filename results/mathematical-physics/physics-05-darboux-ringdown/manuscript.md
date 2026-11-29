---
title: "What two detectors can learn from Darboux-isospectral ringdown"
author: "Pomirleanu Vlad-Andrei"
date: "29 November 2026 | Research draft"
---

## Abstract

We study discrimination between known one-dimensional wave potentials from complex residues of simple outgoing poles. A common source gives a residue vector proportional to the corresponding modal evaluation vector. For a first-order Darboux pair, a calibrated two-detector ratio distinguishes the potentials exactly when the Darboux multiplier differs at the two positions. Sensors on one free exterior are blind, whereas opposite exterior sensors distinguish at every admissible common pole. For an analytic nonconstant Darboux superpotential, two generic positions and two common distinct squared energies are necessary and sufficient when relative detector gain is unknown but constant across poles. For an incomplete finite measurement graph, exact ambiguity is a vertex-gauge condition and the deterministic error radius is computable by a finite, phase-wrap-consistent cycle algorithm. We also give exact sampling and corruption criteria under polynomial relative gain drift. These results concern ideal pole data of specified scalar wave models, not source or potential identification from measured gravitational-wave ringdown.

## 1. Wave model and common source

Let $W$ be a real continuously differentiable superpotential and $E_0$ a real factorization energy. Define
$$
D=\partial_x+W,\quad D^*=-\partial_x+W,\quad
H_-=D^*D+E_0,\quad H_+=DD^*+E_0 .
$$
The potentials are $V_\pm=W^2\pm W'+E_0$. We use the temporal convention $e^{-i\omega t}$ and energy $E=\omega^2$. We compare the same scalar observable in the same spatial coordinate and field convention. Suppose the outgoing Green kernels are meromorphic near each tested pole, the poles are simple, and the outgoing spaces at the pole are one-dimensional. The Darboux map must preserve the outgoing boundary conditions. This is checked directly below for free exteriors, away from threshold and $E_0$. No statement about repeated poles or arbitrary detector operators is made.

One common source is the point impulse $\delta(t)\delta(x-x_s)$, with $x_s$ off the nodes of both modes at all tested poles. A single such point can be chosen in any open source interval for finitely or countably many modes: the zeros of a nontrivial second-order ODE solution are isolated, since an accumulation would force its value and first derivative to be zero. A compact extended source can also be used if its mode overlaps are nonzero. The excitation at each pole is treated as a distinct, possibly model-dependent, unknown nonzero complex scalar. We do not prescribe any Darboux transformation of the physical source.

In each candidate let $f_L,f_R$ be the left and right outgoing Jost solutions. Its Green kernel has the form
$$
G(\omega;x,y)=\pm\frac{f_L(\omega,x_<)f_R(\omega,x_>)}{\operatorname{Wr}(f_L,f_R)(\omega)} .
$$
At a simple Wronskian zero the two numerator solutions are multiples of a common nonzero mode $\psi$, so the residue is the rank-one kernel $C\psi(x)\psi(y)$, $C\ne0$. This is a complex bilinear product, not a Hermitian one. The common source therefore gives a detector vector $a_n(\psi_n(x_i))_i$ at pole $n$, with $a_n\ne0$ but unknown. A dark source overlap yields no ordinary ratio; darkness with guaranteed forcing may be additional information, but is not used. We likewise exclude detector nodes when forming ordinary quotients.

## 2. Single-pole discrimination and exact exterior exceptions

Since $H_+D=DH_-$, at an admissible common pole the partner mode is $\varphi=D\psi$ up to a nonzero scalar. Indeed $D\psi\equiv0$ would force $E=E_0$. Off nodes write
$$
F_E(x)=\frac{\varphi(x)}{\psi(x)}=\frac{\psi'(x)}{\psi(x)}+W(x).
$$

**Theorem 1.** A calibrated complex ratio at detectors $x_1,x_2$ distinguishes the Darboux pair at a tested pole if and only if $F_E(x_1)\ne F_E(x_2)$. For several poles with independently unknown excitations, the models alias exactly when these equalities hold at every pole.

**Proof.** The two models give $a_-(\psi(x_1),\psi(x_2))$ and $a_+(\varphi(x_1),\varphi(x_2))$. Their projective vectors coincide exactly when the two-by-two determinant vanishes; division by the nonzero product $\psi(x_1)\psi(x_2)$ gives the stated criterion. $\square$

The mode equation also gives
$$
F_E'=E_0-E+2WF_E-F_E^2 .
$$
If $F_E$ is constant on an interval, it is a nonzero constant because $E\ne E_0$; the equation then makes $W$ constant there. Thus real analytic nonconstant $W$ implies discrete blind second-detector positions away from nodes for any fixed first sensor. One cross-multiplies $F_E(x_2)=F_E(x_1)$ to get a nonidentically-zero analytic level function. Smoothness still gives a distinguishing pair on any interval where $W$ varies, but not necessarily discrete exceptional positions.

For free exteriors assume both potentials vanish outside a bounded interval, with $W=w_L$ and $W=w_R$ in the left and right exteriors. Then $w_L^2=w_R^2=-E_0$ and outgoing slopes are respectively $-i\omega$ and $i\omega$. Thus the exterior values of $F_E$ are $w_L-i\omega$ and $w_R+i\omega$. Two same-side sensors always alias. Opposite-side sensors never alias at a nonzero, non-factorization common pole: their equality would force $w_L-w_R=2i\omega$, giving $\omega=0$ if the tail values are equal, or $\omega^2=E_0$ otherwise. To verify outgoing normalization, apply $D$ to each Jost solution and divide by its respective nonzero exterior factor. On $(\psi,\psi')$ the Cauchy-data transformation matrix has rows $(W,1)$ and $(W^2+E_0-E,W)$, determinant $E-E_0$. Its Wronskian factor and the nonzero normalizers preserve resonance location and simplicity. Exactly free exteriors, not merely detectors far from a long-range tail, are required for these exact conclusions.

With unknown relative complex gain constant across poles, opposite-side detectors compare the ratio multiplier
$$
G(\omega)=\frac{w_L-i\omega}{w_R+i\omega}.
$$
For $w_L=w_R\ne0$ it is injective, so two distinct frequencies distinguish. For $w_L=-w_R$ it is identically $-1$, invisible to any number of exterior poles with unknown relative gain and also invisible to calibrated powers. This last case illustrates why knowing the phase convention matters.

### A damped solvable fixture

Take $W=-\tanh(x)/3$, $E_0=-1/9$, with $V_-=(2/9)\operatorname{sech}^2x$ and $V_+=-(4/9)\operatorname{sech}^2x$. At $\omega=-2i/3$ the outgoing modes are
$$
\psi=\cosh(x)^{2/3},\qquad \varphi=\tfrac13\tanh(x)\psi .
$$
The ODEs follow by differentiation. For simplicity of the pole use the standard Pöschl–Teller connection formula with $y=(1+\tanh x)/2$ and hypergeometric parameters $1/3-i\omega,2/3-i\omega;1-i\omega$. The left outgoing mode has right incoming coefficient
$$
\frac{\Gamma(1-i\omega)\Gamma(-i\omega)}
{\Gamma(1/3-i\omega)\Gamma(2/3-i\omega)} .
$$
Only the last reciprocal Gamma factor vanishes at the stated frequency, and the zero is simple. The nonzero Darboux normalizers and Wronskian factor give the same simple pole in the partner. The multiplier $F_E=\tanh(x)/3$ is strictly increasing, so every distinct admissible pair distinguishes; the partner node is at $x=0$. The common source at $x_s=1$ and detectors $x_1=2,x_2=3$ are one explicit choice. This is not a globally stable time-evolution fixture: the attractive partner also has a bound mode at the excluded factorization energy.

## 3. Finite candidate catalogues and minimal measurements

Write $M_h(i,n)$ for the nonzero mode evaluation of candidate $h$ at detector $i$ and pole $n$. A measured entry is $Y_{in}=g_i a_n M_h(i,n)$, with nonzero gain $g_i$ constant across poles and nonzero pole excitation $a_n$ common across detectors. If gains are calibrated divide them out. A frequency-specific multiplier shared across detectors is absorbed into $a_n$; arbitrary independent gain at each detector and pole, in contrast, can absorb every entry and makes the finite candidate problem unidentifiable.

**Theorem 2 (graph criterion).** On a measured detector–pole bipartite graph let $q_{in}=M_h(i,n)/M_{h'}(i,n)$. With unknown constant detector gains the candidates alias exactly when $q_{in}=u_i v_n$ on measured edges. Equivalently every alternating cycle product is one.

**Proof.** Vertex factors cancel around a cycle. Conversely, choose factors to match a spanning forest. Each additional edge matches exactly when its fundamental cycle has unit alternating product. $\square$

A forest is always blind. The smallest possible distinguishing graph is a four-cycle, using two detectors at two poles and their complex double ratio. A finite catalogue is separated exactly when every pair has a distinguishing cycle in the chosen graph. With calibrated gains each pole column has only an excitation gauge; two detectors at one pole are the smallest potentially separating design. These statements use nonzero residues; distinct known zero patterns give separate information.

**Theorem 3 (generic sufficiency).** For an analytic nonconstant first-order Darboux pair, two generic positions suffice at one common visible admissible pole when gains are calibrated. With unknown constant complex gains they suffice at any two common visible admissible poles with distinct squared energies, and these counts are minimal.

**Proof.** For the unknown-gain case, suppose $F_E=cF_{E'}$ on an open interval for some $c\ne0$. The Riccati equations give
$$
(c^2-c)F_{E'}^2=(E_0-E)-c(E_0-E').
$$
If $c=1$, the energies coincide; otherwise $F_{E'}$ is constant, forcing $W$ constant. Both are contradictions. Thus $F_E/F_{E'}$ is not locally constant, and the second-detector blind level set for the double ratio is discrete away from nodes. Necessity is the forest result. The calibrated case follows from Theorem 1. $\square$

For a finite family whose pairs satisfy the hypotheses, the same generic positions work by taking a finite union of exceptional sets. More generally one may use the union of pair-specific witness poles when each pair has two cross-candidate pole profiles whose quotients are not proportional. A chain of Darboux steps does not automatically establish this for nonadjacent candidates. With calibrated gains, proportional modes at a common energy would force two analytic potentials equal off isolated nodes, so distinct analytic potentials already separate generically at a single common pole.

Power measurements obey the graph criterion over the positive reals with $|M_h|^2$, but lose the complex generic guarantee. In a real potential the outgoing poles $\omega$ and $-\bar\omega$ have conjugate modes up to scalar. Their magnitude profiles yield proportional cross-candidate ratios, so these two poles alone are blind with unknown power gains even when their squared energies differ.

## 4. A sharp circular error margin and a finite algorithm

For $z\ne0$ define $\|z\|_{\log}=\max(|\log|z||,\operatorname{dist}(\arg z,0\bmod 2\pi))$. It is subadditive under multiplication and its corresponding distance is the maximum of a real-line metric and a circle metric. For two candidate arrays define
$$
\Delta=\inf_{u,v}\ \max_{(i,n)\ {\mathrm{measured}}}
          \|q_{in}/(u_i v_n)\|_{\log}.
$$
Omit the detector gauge $u$ if calibrated. This infimum is attained: one vertex factor can be fixed in each connected component, bounded residuals bound log magnitudes along paths of a spanning tree, and angles already live on compact circles.

**Theorem 4 (sharp radius).** With independent deterministic error of at most $\epsilon$ in the log metric at each raw measured entry, the two sets of possible observations are disjoint if and only if $\Delta>2\epsilon$.

**Proof.** A common observation lies within $\epsilon$ of two fitted arrays; the triangle inequality gives $\Delta\le2\epsilon$. Conversely choose minimizing vertex factors. At each raw entry take a midpoint on a shortest log-magnitude and circular-phase geodesic between the predictions. Each midpoint is feasible for both when $\Delta\le2\epsilon$. $\square$

For a finite catalogue the minimum pairwise margin controls deterministic recovery. Zero exact distance means a genuine noiseless alias. Even when every pair is separated, allowing a sequence of candidate pairs with vanishing margins rules out a positive uniform radius on that larger prior. There is also no uniform *absolute* noise guarantee without an amplitude floor: reducing the two unknown excitations together makes the absolute signal difference arbitrarily small while leaving the ratios unchanged. If a measured signal is bounded away from zero and a relative multiplicative disturbance obeys $|e|\le\eta<1$, its log metric error is at most $-\log(1-\eta)$ by the power series for $\log(1+e)$.

For one four-cycle the distance is exactly one fourth the norm of its alternating product of $q$. The lower bound follows by the triangle inequality along four edges. For equality, choose a shortest complex logarithm of the cycle product and distribute one quarter to each of the four log residuals with alternating signs. The corrected quotient then has unit cycle product and is an exact gauge. Likewise the calibrated two-detector, one-pole design has distance one half the log norm of the candidate-ratio quotient. Larger networks require accounting for coupled angular wraps.

### Exact cycle computation with shared lifts

Orient measured edges from detectors to poles, writing the logarithm of the vertex product as a potential difference by reversing the sign at detector vertices. For real edge data $x_e$, let
$$
Q(x)=\max_C\frac{1}{|C|}
           \left|\sum_{e\in C}\sigma_{C,e}x_e\right|,
$$
where $C$ ranges over simple undirected cycles, $\sigma$ follows the chosen edge orientation, and $Q=0$ on a forest. This equals the least possible maximum absolute residual over real vertex potentials. Indeed a bound $t$ is equivalent to two difference constraints on each edge, with directed costs $x_e+t$ and $-x_e+t$. The constraints are feasible exactly when there is no negative directed cycle, by taking shortest-path potentials from a common super-source. Backtracks contribute $2t$ and simple cycles in their two directions give precisely the inequalities expressed by $Q$. Thus log-magnitude distance equals $Q((\log|q_e|)_e)$.

For phase, choose principal values $\theta_e\in(-\pi,\pi]$ and a spanning forest. One must minimize $Q(\theta+2\pi k)$ over integer edge lifts. A finite exact enumeration suffices: set $k=0$ on tree edges and restrict each chord lift to $[-n,n]$, where $n$ is the number of vertices. Zero angular potentials already give residual at most $\pi$. For any fit within that bound, add integer multiples of $2\pi$ to vertex potentials successively along the forest to zero its lifts. Each forest edge then has absolute potential difference at most $2\pi$. Along the path of a chord the corresponding difference is at most $2\pi(n-1)$, and the chord phase and residual contribute at most another $2\pi$; hence its lift is in the stated range. Conversely every lift considered represents a legitimate angular fit after reducing potentials modulo $2\pi$. Magnitudes and phases can be adjusted independently, so $\Delta$ is the maximum of the real and angular distances. The enumeration is finite, not claimed efficient in the number of chords.

Individual wrapped cycle tests are not enough to compute this margin. For the complete graph with two detectors and three poles, assign oriented phases along the three two-edge detector-to-detector paths to be $0,2\pi/3,-2\pi/3$. Every principal cycle phase divided by cycle length is at most $\pi/6$. But any simultaneous real lifts of the three angles must span at least $4\pi/3$ (their largest empty circular arc has length $2\pi/3$), and that span is attained. The lifted cycle norm is one fourth the span, so the true angular margin is $\pi/3$. Treating each cycle's wrap as independent underestimates this margin by two.

## 5. Polynomial relative gain across poles

Fix two detectors and assume the unknown relative complex gain at pole coordinate $x$ is $\exp(P(x))$, where $P$ is a complex polynomial of degree at most $k$. The real coordinate $x$ is declared by the calibration model, not presumed equal to a frequency or to an index without justification. Let $R_j$ be the corresponding complex detector ratio at unit gain and $q_j=R_j/R'_j$ for two candidate models. Independent unknown pole excitations still cancel. Each candidate may fit a different gain polynomial.

At $k+2$ equally spaced coordinates let $w_j=(-1)^{k+1-j}\binom{k+1}{j}$, $0\le j\le k+1$. The models agree exactly after calibrating if and only if
$$
\prod_j q_j^{w_j}=1 .
$$
Necessity is the vanishing forward difference of order $k+1$. For sufficiency take arbitrary complex logarithms on the first $k+1$ nodes and interpolate a polynomial. The last reading agrees upon exponentiation because its contrast coefficient is one. With more equally spaced nodes the same reasoning works recursively if every consecutive window has unit contrast. With at most $k+1$ poles, interpolation fits any ratios. Thus $k+2$ poles are necessary and potentially sufficient; sufficiency requires a nonunit observed contrast for the candidate pair. For $k=1$ the three-point invariant is $q_0q_2/q_1^2$.

For $k+2$ readings, the sharp bounded-error criterion with independent log-metric error $\epsilon$ on each raw detector–pole entry is
$$
\left\|\prod_j q_j^{w_j}\right\|_{\log}>2^{k+3}\epsilon .
$$
The coefficient sum is $2^{k+1}$; two raw entries per ratio and two competing error budgets account for the additional factors of two. Sharpness follows by selecting one shortest log of the contrast and assigning it to raw entries with signs of their contrast coefficients, equally in magnitude with denominator $2\sum |w_j|$. After removing these residuals, the contrast is unit, hence exactly reproducible by gain drift. Midpoints produce a shared noisy observation whenever the display fails. For $k=0$ this is the four-entry $\|C\|_{\log}>8\epsilon$ criterion. These calibrations concern gain drift only; the description does not cover motion or model changes during measurement.

## 6. Unidentified corrupted poles and unequal spacings

Suppose up to $s$ whole-pole ratios can be replaced arbitrarily and the corruption locations are unknown. Each compared hypothesis gets its own mask. For rational pole coordinates affinely rescale to distinct integers. For a subset $J$, form the integer matrix $X_J$ with rows $(1,x_j,\ldots,x_j^k)$. Exact agreement after relative gain drift holds on $J$ if and only if
$$
\prod_{j\in J}q_j^{w_j}=1
\qquad\text{for every vector in an integral basis of } \ker_{\mathbb Z}(X_J^T).
$$
For magnitudes, the real left-kernel characterizes the image of the log-linear calibration map. For angles, apply an integer Smith normal form. The unimodular changes of coordinates are circle-torus automorphisms, and multiplication by any nonzero integer maps the circle onto itself. Hence only the left-null coordinates impose angle constraints, exactly the integer characters displayed. For $|J|=k+2$ there is one primitive contrast; it need not be a consecutive finite difference.

**Theorem 5 (outlier criterion).** For $n$ available poles a candidate pair is always distinguishable with at most $s$ corrupted ratios precisely when every subset of $n-2s$ poles has at least one nonunit contrast (no separation is guaranteed if $n-2s\le0$). Hence $n\ge k+2+2s$ is necessary for a possible separation; at equality the subset checks exactly certify any specified pair.

**Proof.** Two compatible hypotheses share at least $n-2s$ good positions and must agree there after fitting their gains. Conversely if they can agree on that many positions, split the remaining disagreements into two masks of size at most $s$ and build a shared observation by copying the good prediction on each mask. If $n-2s\le k+1$, any surviving subset is exactly interpolable. $\square$

Consecutive windows do not suffice with corruption. For $k=1,s=1$ and five equally spaced nodes, take quotients $(1,2,1,4,1)$. Every consecutive triple has nonunit contrast, but indices $0,2,4$ agree identically; the other two positions can be split across the masks. At the minimal count $n=k+2+2s$, with good raw entries also subject to log error $\epsilon$, the sharp criterion on *each* retained subset is
$$
\left\|\prod_{j\in J}q_j^{w_j}\right\|_{\log}
              > 4\epsilon\sum_{j\in J}|w_j|,
$$
using its primitive integer contrast. Necessity and sufficiency follow from the same residual split and midpoint argument as in Section 5, followed by the mask construction. Nothing here treats mislabeled spectral poles as merely bad scalar readings.

## 7. Limits, relation to prior work and reproducibility

The Darboux intertwiner and its axial/polar black-hole application are classical [1]; the outgoing Jost/Wronskian description is explicit in [2]. Different Schwarzschild axial/polar excitation factors and their Chandrasekhar relation also appear in [3]. The present observable is instead a finite-position complex ratio with unknown independent excitation amplitudes as nuisances. The solvable fixture uses the Pöschl–Teller machinery discussed by Ferrari and Mashhoon [4]. We do not claim priority for these standard ingredients or that these results infer anything about current gravitational-wave data. Real observations require calibrated detector operators, error estimates for residue extraction, treatment of overlapping modes and continuum contributions, and justification of any across-pole calibration model.

The work archive includes symbolic checks for the factorizations, fixture modes, the Gamma zero and the exterior Möbius law; finite graph-gauge and circular-margin replays; and exact polynomial-drift and corrupted-pole examples. These checks replay the algebra and examples, not the logical coverage of the analytic hypotheses.

1. K. Glampedakis, A. D. Johnson and D. Kennefick, “The Darboux transformation in black hole perturbation theory,” Phys. Rev. D 96, 024036 (2017). [arXiv:1702.06459](https://arxiv.org/abs/1702.06459).
2. L. Hui, D. Kabat and S. S. C. Wong, “Quasinormal modes, echoes and the causal structure of the Green’s function,” JCAP 12, 020 (2019), §3. [arXiv:1909.10382](https://arxiv.org/abs/1909.10382).
3. H. O. Silva, G. Tambalo, K. Glampedakis, K. Yagi and J. Steinhoff, “Quasinormal modes and their excitation beyond general relativity,” Appendix B. [arXiv:2404.11110](https://arxiv.org/abs/2404.11110).
4. V. Ferrari and B. Mashhoon, “New approach to the quasinormal modes of a black hole,” Phys. Rev. D 30, 295 (1984). [doi:10.1103/PhysRevD.30.295](https://doi.org/10.1103/PhysRevD.30.295).
