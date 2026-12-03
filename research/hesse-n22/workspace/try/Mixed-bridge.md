# Mixed contact costs and projective selection

The unrestricted lower bounds obtained here are $74377460209/110940450000$ for qutrits and $28555848226133/50907059200000$ for ququarts. The rank-one ququart pole alone exceeds .65. The unrestricted .75 and .60 targets and the global minimizers are open.

## Sharp purity theorem

For normalized positive costs $B_i$ supported on $P_i^\perp$, with $\sum c_i P_i=I_d$ and unit rank-one $P_i$, let $\rho$ minimize purity in their convex hull. In every dimension $d\ge2$,
$$
 t=\operatorname{tr}\rho^2\le \frac1d+\frac{(d-2)^2}{d(d-1)} .
$$
To prove this, it suffices to bound the distance of the hull from $I/d$. If that distance is positive, its outward direction $T=(\rho-I/d)/\|\rho-I/d\|_F$ is traceless Hermitian of unit Frobenius norm. Projection onto a convex set gives $\operatorname{tr}TB_i\ge\|\rho-I/d\|_F$ for every i.

Let $p(z)=\det(zI-T)$ and let $\tau$ be the largest root of $p'$. For $z>\tau$ below the largest eigenvalue of T, interlacing puts z strictly above its second eigenvalue. The identity
$$
 \sum_i c_i\det(zI_{P_i^\perp}-T|_{P_i^\perp})
 =\operatorname{tr}\operatorname{adj}(zI-T)=p'(z)>0
$$
uses compression and the contact frame resolution. At least one term is positive. By interlacing the compression has at most one eigenvalue above z, so its largest eigenvalue is less than z. For $z$ above the largest eigenvalue the conclusion is immediate. Taking the limit gives $\min_i\operatorname{tr}TB_i\le\tau$. The roots of $p'/d$ have sum zero and sum of squares $(d-2)/d$, by comparing its first two nonleading coefficients. Cauchy–Schwarz on the remaining $d-2$ roots gives $\tau^2\le(d-2)^2/[d(d-1)]$. For $d=2$ the single root is zero.

Equality is possible with rank-one costs. Use contacts on the coordinate axes, $u=(1,\ldots,1)/\sqrt d$, and costs on the normalized projections of u onto each coordinate complement. Permutation averaging minimizes purity within this orbit hull. The average has eigenvalue $(d-1)/d$ on u and $1/[d(d-1)]$ on its complement. In particular the exact maximum t is $1/2$ or $7/12$ in dimensions three and four, respectively.

In dimension three, if $\alpha_i\le a$, one also has $t\le1/3+a^2/4$. Indeed test the frame-weighted cost average in any traceless unit direction T. The isotropic terms $(I-P_i)/2$ average to $I/3$. The remaining terms are bounded in that direction by $a/2$ times the mean eigenvalue spread of the two-dimensional compressions. Their mean squared spread under weights $c_i/3$ is $2-4/3+\sum_i(c_i/3)(\operatorname{tr}P_iT)^2\le1$, by variance positivity. The proposed $(1+\bar\alpha^2)/4$ fails already at $\alpha_i=0$, since $t=1/3$ there.

For a minimizing decomposition $\rho=\sum p_i B_i$, put $p_i^{(2)}=\operatorname{tr}B_i^2$. The off-diagonal weighted mean gives
$$
 \max_{i\ne j}\|B_i-B_j\|_F^2\ \ge\
 \frac{2(\sum_i p_i p_i^{(2)}-t)}{1-\sum_i p_i^2}.
$$
The fraction is the exact off-diagonal average; sharpness of the diameter estimate for every contact profile is open. For $\rho\ne I/d$ the supporting hyperplane permits a decomposition with at most $d^2-1$ terms by Carathéodory. At the center use $d^2$. A one-term decomposition can be handled separately; a nonzero distance bound requires positive variance.

## Binary selection with arbitrary traces

Put $s_i=\operatorname{tr} A_i>0$, $B_i=A_i/s_i$, and $X_i=B_i-I/d$. A zero cost immediately admits a constant-label strategy. Write $\lambda_1\ge\cdots\ge\lambda_d$ for the eigenvalues of $s_bX_b-s_aX_a$. With k columns labeled a and the rest b, the maximal score is exactly
$$
 \sum_{j\le k}\lambda_j-v[ks_a+(d-k)s_b]/d .
$$
This follows by selecting the top k eigenvectors. In dimension three it recovers both ordered (2,1) formulas. In dimension four it includes (2,2) and both (3,1) orders.

Let V be the best two-label visibility. All intermediate partial sums are bounded by the linear expression above with v replaced by V. Thus the sorted centered eigenvalue vector is majorized by V times the centered vector formed from $(s_b,0,\ldots,0,-s_a)$. Squaring and summing gives the following invariant lower bound:
$$
 V^2\ge
 \frac{s_as_b\|B_a-B_b\|_F^2+(s_b-s_a)[s_b(p_b^{(2)}-1/d)-s_a(p_a^{(2)}-1/d)]}
 {2s_as_b+(1-1/d)(s_a-s_b)^2}.
$$
For fixed traces and centered Hilbert–Schmidt norm, the spectral step is tight when the centered difference has the majorizing spectrum. For different spectral purities, evaluating only the distance and omitting the second numerator term can overstate the guarantee. The full formula or exact eigenvalues use both parts of the mixed cost.

For common purity p the bound is at least $\min(\|B_a-B_b\|_F^2/2,(p-1/d)/(1-1/d))$. For qutrits of a common anisotropy a set $p=(1+a^2)/2$, $t_0=\min(1/2,1/3+a^2/4)$. A universal binary guarantee squared is
$$
 b(a)^2=\min\{(9/8)(p-1/3),(8/7)(p-t_0)\}.
$$
This applies to arbitrary traces. In particular above $a=\sqrt{2/3}$ the guarantee is $a\sqrt{4/7}$, improving the previous pure-ray perturbation estimate. The envelope of this specific estimate and $1-.243(1+a)$ has a minimum of about .581977. Exactly it is $1-.243(1+a_0)$, where $a_0\in(.71,.73)$ solves $(1-.243(1+a_0))^2=(8/7)(1/6+a_0^2/4)$. The binary estimate increases and the polar estimate decreases throughout. This computes the minimum of these *guarantees for a common profile*. It does not optimize the actual selectors or handle varying anisotropy by replacing it with the mean. As a concrete illustration take the three coordinate contacts with each cost diagonal $1/2,1/2$ on its complementary plane and off-diagonal $a/2$. Each pair difference has eigenvalues $0,\pm\sqrt{1/4+a^2/2}$ by exchange symmetry and its squared trace norm calculation. At $a=1/2$ even the exact binary branch gives only $\sqrt{3/8}$, although the three-label coordinate basis has zero cost.

## Four-dimensional poles

At pure rank one, use $p=1$, $t\le7/12$, and 15 terms off-center. This gives
$$
 v_{4,\mathrm{rank1}}\ge\sqrt{(15/14)(1-7/12)}=5/\sqrt{56}.
$$
At the center the 16-term estimate is stronger. A six-label example bounds this pole strictly below one. Use costs on $\phi_{j,\pm}=(\sqrt3 e_0\pm e_j)/2$, with contacts of weight $2/3$ on $\psi_{j,\pm}=(e_0\mp\sqrt3 e_j)/2$, for $j=1,2,3$. The effects sum to I. For any labeled basis let z be the summed cost. Using $2e_0=\sqrt3\phi+\psi$ on each label and the Euclidean triangle inequality gives $\sum|\langle\psi_i,u_i\rangle|^2\ge(2-\sqrt{3z})^2$ for small z. Every column is within $\sqrt{8\sqrt{3z}}$ of its selected contact line, after choosing phases. Two orthogonal columns then force some two selected contact vectors to have absolute inner product at most $2\sqrt{8\sqrt{3z}}$. Their overlaps are all at least $1/4$, even allowing repetitions. This excludes $z\le10^{-6}$ and gives visibility below .999999 on this example.

For spectrally flat rank two, $B_i\le(I-P_i)/2$. The frame-weighted average has operator norm at most $3/8$, hence purity at most $11/32$. The stronger visibility estimate here uses the polar selector. Flat rank-two costs cost at most $3/2$ times the corresponding isotropic cost on every column. This gives $v\ge1169/2000=.5845$ with arbitrary traces, and $1-(3/2)(1-14402471/19200000)>.625$ with equal traces. Rank two with arbitrary eigenvalue ratio retains the unrestricted guarantee below. More generally the .723 selector gives $1-3r(1-.723)$ if all normalized costs have top eigenvalue at most r. Rank-two costs can approach the sharp $7/12$ purity bound by adding an arbitrarily small second eigenvalue on the contact complement in the equality construction.

## Recovery from binary draws of the fixed ternary simulator

The previous Gram simulator draws three labels independently with probabilities $\pi_i=c_i/d$. Its visibility is w, and its total score at v is $(w-v)\bar s$, with $\bar s=\sum_i\pi_i s_i$. A strategy always outputting label i scores $-vs_i$. Removing such components from the simulator increases its unnormalized score by v times their trace-weighted mass. A positive remaining average gives a physical basis. The fixed Gram parameter rows are replayed in the archive.

Consider a singleton ray X and a repeated ray Y, $x=\operatorname{tr}XY$. In the unnormalized two-label POVM on this draw, the singleton has effect $F=(h-\operatorname{tr}T/3)I+T$, and the repeated label has effect $3hI-F$. Here
$$
\begin{aligned}
h&=1/3+a(1+2x-3/d)+b(x-1/d^2),\\
T&=A X+B Y+C(XY+YX),\\
A&=2(c+f)/3+2Lx,\quad B=(-2c+4e-2fx+4gx)/3-2L,\quad C=-2(e+g)/3 .
\end{aligned}
$$
These identities come from substituting $(X,Y,Y)$ into the fixed Gram formula. The ququart wedge is zero and its spare dimension has the same scalar as the perpendicular block. If the labels are distinct the verifier proves $F\ge uI$ and $3hI-F\ge(m+jx)I$ on the whole interval $0\le x\le1$. To check this, $T$ has plane trace $A+B+2Cx$ and determinant $(1-x)(AB-C^2x)$. The two perpendicular scalars, plane traces and plane determinants reduce to positive polynomials of degree at most three. Exact Bernstein subdivision checks each. This extracts both constant strategies simultaneously: the remainder is a positive two-effect measurement with scalar sum and is simulated by measuring its eigenbasis with classical responses.

All three labels identical already supply mass $3h_*\pi_i^3$, $h_*=1/3+a(3-3/d)+b(1-1/d^2)$. Add the repeated-i contributions using $\sum_j\pi_j\operatorname{tr}(P_iP_j)=1/d$. Their combined mass with the identical draws is
$$
3(h_*-m-j)\pi_i^3+3(m+j/d)\pi_i^2 .
$$
The singleton-i contributions give at least $3u\pi_i(1-\pi_i)^2/(d^2-1)$ by Cauchy–Schwarz. A rank-one extreme contact frame uses at most $d^2$ labels; refine first, select extreme contact weights, then coarsen. Since $\pi_i\le1/d$, the singleton term recovers a fraction at least $3u(1-1/d)^2/(d^2-1)$ of $\bar s$.

For $s_{\max}/s_{\min}\ge R$ one basis column through a greatest-trace contact and the remaining columns assigned the least-trace label suffice if $(1-v)(R+d-1)\ge d$. Otherwise scale traces to $[1,R]$. Pad with zero-weight labels and dummy unit traces. Set $x_i=d^2\pi_i$ so $0\le x_i\le d$ and their mean is one. Write $U=3(h_*-m-j)/d^4$, $Z=3(m+j/d)/d^2$. At both endpoints $s=1,R$ the verifier proves
$$
 s(Ux^3+Zx^2-Mx)-K(x-1)>0,\qquad 0\le x\le d .
$$
Affinity in s and summation give recovery at least $M\bar s$ in addition to the singleton term. The resulting certified v is $w/[1-M-3u(1-1/d)^2/(d^2-1)]$.

| d | w | m | j | u | R | K | M |
|---|---|---|---|---|---|---|---|
|3|74377460209/112500000000|.0189|.090|.0004|7.12|.039163|.013796|
|4|28555848226133/51200000000000|.0166|.076|.00012|6.12|.014710|.005708|

The unrestricted improvement uses this binary-draw recovery. A uniform improvement of the same size from steering the volume-sampled polar alone has not been established.

## Triple steering and finite certificates

On a chosen triple start at the weighted polar and retain the best value seen. For two assigned columns spanning V, diagonalize $V^*(A_i-A_j)V$ and give the lowest direction to i, the other to j. This globally optimizes the pair rotation at fixed third column and fixed labels, so keeping the original basis as an alternative is valid. The available selector takes the maximum over the polar distribution, all binary spectra, steered triples, and the preceding simulator branch. The same pair rotation works inside any ququart pivot basis; the frozen Flagged Hesse tilt test is replayed. No uniform lower bound on the *extra* gain from these rotations follows from their monotonicity.

The diagnostic sampled rational real Parseval frames and complementary axes, running three full pair-rotation sweeps per triple, over 119 mixed tuples across $n=4,\ldots,9$. A second optimization varied all complementary real cost matrices and traces on 25 fixed frames. At trial v the full-rank complementary costs, a bound on the polar expectation, and upper bounds on both ordered binary scores are simultaneous linear matrix inequalities. Bisection proposed one difficult tuple, whose costs were projected back to the exact rational contact complements. These are finite searches; their real frames do not exhaust the complex domain.

| Retained tuple | Labels | Rigorous interval for the true visibility over all complex labeled ONBs |
|---|---:|---|
| Smallest polar/binary diagnostic in the initial sample | 9 | (.996035,.996038) |
| Smallest steered diagnostic in the initial sample | 5 | (.936934,.936937) |
| Optimized against polar and binary | 9 | (.999194,.999197) |

For the last tuple the **actual** weighted-polar expectation combined with every binary basis lies in $(.800,.811)$. It illustrates how a poor two-branch score can coexist with a nearly perfect three-label basis. For each proposed polar factor the verifier constructs a rational orthogonal V by reflections. For the weighted column matrix T take a rational symmetric H close to $V^*T$, and enclose $\|T-VH\|_F\le e$ and $H\ge\delta I$. Optimality of the true polar U gives $\delta\|U-V\|_F^2/2\le e\|U-V\|_F$ by comparing their real traces against T. This bounds cost errors under the determinant probabilities, with a trivial range bound for ill-conditioned subsets. Exact positive-definiteness also checks the upper test for every binary order.

Each lower visibility certificate gives a rational ONB via Householder reflections. For every unordered multiset of three labels the upper certificate gives rational Y and $t_j$ with $A_{i_j}-Y-t_j I\succ0$. Thus the total cost exceeds $\operatorname{tr}Y+\sum t_j$ on every labeled complex basis, including repeated labels. These two sides enclose the actual optimum independently of the quality of the numerical search.

The sharper previously known mixed benchmark is the five-outcome tetrahedron plus flag with exact fixed-cost threshold .79845220447136… . To exhibit the costs explicitly, use the attaining witness parameters $v,g,b$ in Master-ladder.md, plane Q, flag F, $q=(1-v)/3$, $\gamma=b+q(1+g)$, and $y=v+\gamma$. Its costs are $A_i=v(Q-P_i)-(\gamma+vg)F$ and $A_f=yQ$, with effects $P_i/2$ and F respectively. They annihilate their contacts. They are the common dual shift $yQ-D_v(W_i)$; at the certified witness equality the contact score is zero. All traces are positive, so the fixed tuple has exactly that same threshold. This is an upper example; identifying the global mixed minimizer would require a matching universal bound. The remaining certified widths are $t_3-74377460209/110940450000$ and $v_*(H)-28555848226133/50907059200000$, where $t_3$ and $v_*(H)$ are the prior exact Hesse thresholds. These are widths of the current bounds, not distances to a known minimizer.

## Replay

Run the standalone archive with Python 3.10 or newer and assertions enabled. It contains the cost tuples, all rational basis and dual certificates, and the earlier Gram, polar and threshold verifiers used above. It requires no numerical packages. The optional mixed_diagnostic.py reproduces the initial floating-point sample with NumPy and takes a **new** output filename as its argument.
