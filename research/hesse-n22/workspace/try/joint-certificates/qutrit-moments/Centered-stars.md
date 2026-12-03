# A joint contradiction for general qutrit costs below the Hesse threshold

Every finite complex qutrit POVM is projectively simulable at visibility **2703/4000 = 0.67575**. All cost traces, ranks and orientations are allowed. The proof uses a common distribution on the three selected labels, three new mean-zero terms in their conditional measurement, and a joint score inequality. The gap from 0.67575 to the Hesse visibility remains open.

## The ternary simulator

Use a physical contact from Helstrom duality with kernel rays $P_i$ and positive frame weights $c_i$ satisfying $\sum c_iP_i=I_3$. Refine the optimal POVM and reduce the weights to a vertex, leaving at most nine positive labels. Merging reports from refined rays is allowed. Put $p_i=c_i/3$. The independent proposed rays $X,Y,Z$ then have mean $I/3$. Write $x_{UV}=\operatorname{tr}(UV)$ and $[B]_0=B-\operatorname{tr}(B)I/3$. Let $\operatorname{cent}$ denote the indicated expression minus its cyclic mean over which of $X,Y,Z$ receives the report.

Start with the seven-coefficient [Gram simulator](../../Gram-volume-and-flag-lift.md), with new coefficients:
$$
 h_0=1/3+a(x_{XY}+x_{YZ}+x_{ZX}-1)+b(\operatorname{Re}\operatorname{tr}(XYZ)-1/9),
$$
$$
 F_X^0=h_0 I+\big[\operatorname{cent}\{cX+e(YZ+ZY)+f x_{YZ}X+g(YXZ+ZXY)\}
   +L((x_{XY}+x_{XZ})X-x_{YZ}(Y+Z))\big]_0.
$$

For each center $C$ among the three proposals and the other two slots $U,V$, form
$$ f_C=(x_{CU}-1/3)(x_{CV}-1/3).$$
Define $h=h_0+H(f_X+f_Y+f_Z)$ and modify the first effect to
$$
 F_X=F_X^0+(h-h_0)I+
  J\,[f_X X-(f_Y Y+f_Z Z)/2]_0+
  K\,[(f_Y+f_Z)X-f_X(Y+Z)]_0 .
$$
Use the cyclic versions on the other slots. The extra two traceless terms sum to zero across the three reports. Every additional term has conditional mean zero given its reported ray. For any product $f_C U$ appearing here at least one endpoint is neither the reported vertex nor the vector supplying the matrix. Integrating over that endpoint while fixing the two other rays kills its centered overlap. This also applies to each scalar $f_C$. Thus the additional terms redistribute positivity across triples while preserving the simulated measurement in expectation.

Each ternary assignment has effects of common trace $3h$ and total $3hI$. Positivity for every complex triple is checked below. The mean mass $\mathbb E[3h]=1$. Conditioning on one proposed ray in the displayed Gram expression gives raw visibility
$$w=2c/3-4e/9+2f/9+2L/3.$$
Indeed the four centered terms have traceless coefficients $2/3,-4/9,2/9,0$; the $L$ term has coefficient $2/3$. The cyclic contributions have total conditional prefactor $3p_i=c_i$. In dimension three a positive normalized trace-one ternary assignment is a mixture of orthonormal bases. This follows by taking extreme points: three ranks at least two permit at least nine traceless supported real variations against eight global traceless constraints, whereas a trace-one rank-one effect is a projector and the other two effects commute on its orthogonal plane. This argument includes repeated reported labels. The nonconstant mass causes no issue because the ternary strategy is chosen with the joint unnormalized mass $3h\,p_i p_j p_k$.

## One inequality for the ordered and repeated triples

Let $A_i$ be the positive contact costs, $s_i=\operatorname{tr}A_i$. A constant-label strategy passes at once if some cost vanishes. Otherwise rescale so $\min_i s_i=1$. If the largest trace is at least $R=3/(1-v)-2$, give a greatest-trace kernel ray to its own label, and the two perpendicular columns to a least-trace label. Their total cost is at most one; their total assigned trace is at least $R+2$. We may therefore assume $1\le s_i\le R$.

When all proposals coincide the assigned effect is $3h_*I$ with
$$h_*=1/3+2a+8b/9+4H/3.$$
When two labels coincide with ray $Y$ and the singleton has ray $X$, write $x=x_{XY}$. The exact binary checks ensure $F_X\succeq u I$ and $3hI-F_X\succeq(m+jx)I$, where $u,m,m+j>0$. Remove the two specified constant-label branches and keep the positive residual binary measurement. Its effects commute and it is projectively simulable by diagonalization. On three identical labels remove the whole constant branch. A constant-label strategy with label $i$ has dual surplus $-v s_i$ in the cost convention. Thus removal increases the unnormalized surplus by $v$ times its assigned trace-weighted mass.

The raw simulator has surplus $(w-v)\bar s$, with $\bar s=\sum_i p_i s_i$, since its cost under $D_w$ is $(1-w)\bar s$ and its expected trace sum is $3\bar s$. The constant recovery gives the following lower bound on the remaining unnormalized surplus:
$$G=(w-v+3uv\sum_j p_j^2)\bar s+v\sum_i s_i(Ap_i^3+Bp_i^2),$$
$$ A=3(h_*-m-j-u),\qquad B=3(m+j/3).$$
For the repeated label $i$, sum $3p_i^2p_k(m+jx_{ik})$ over $k\ne i$ and use $\sum_k p_k x_{ik}=1/3$. For singleton $i$ the mass is $3u p_i\sum_{k\ne i}p_k^2$. The all-identical contribution is $3h_*p_i^3$.

Pad to nine slots with zero weights. Cauchy gives $\sum_j p_j^2\ge1/9$. The verifier proves, for $0\le p\le1/3$ and both endpoints $s=1,R$,
$$
 s\left[(w-v+vu/3)p+v(Ap^3+Bp^2)\right] > T(p-1/9).
$$
Affinity extends the inequality to every admissible trace. Summation over the common physical weights gives $G>0$. If all 165 labeled roofs had strictly negative surplus then every component of this residual mixture would have strictly negative surplus, a contradiction. The mixture can depend on the physical contact and on the trial visibility. Separation yields projective simulation for every finite POVM.

## Exact coefficient and positivity checks

The ten coefficients $(a,b,c,e,f,g,L,H,J,K)$ are
$$
 \frac{4999}{5000\cdot10^8}(-39484007,65411504,191165285,104584802,-71461703,-33399296,1844476,15505843,7471360,50764902).
$$
The four parameters $(m,j,u,T)$ are $(1272884,7811038,662748,4296423)/10^8$.

For every triple fix phases and coordinates so $Y,Z$ are the projectors on the two unit vectors $(\sqrt{(1+t)/2},\,\pm\sqrt{(1-t)/2},0)$, $0\le t\le1$. The populations of $X$ are $(p_0,p_1,p_2)=(r,(1-r)s,(1-r)(1-s))$. Removing the phases of its three coordinates from the output matrix leaves one relative phase $\theta$ of interest. Put $w_0=\cos^2\theta$, $T_i=(1+t,1-t,0)_i$, $k=\sum T_i p_i/2-1/3$ and $U=k(t^2-1/3)$. Then $f_X=k^2-(1-t^2)p_0p_1w_0$, $f_Y+f_Z=2U$, and the scalar mass change is $H(f_X+2U)$. The two transfer terms add, before trace subtraction, $(Jf_X+2KU)X+(-JU/2-Kf_X)(Y+Z)$ together with a correction in entry $01$ whose coefficient after factoring out $\sqrt{p_0p_1}$ is $-J(t^2-1/3)(1-t^2)(1+e^{2i\theta})/4$. These formulas and the seven-coefficient matrix are implemented directly in `check.py`.

The diagonal entries are polynomials in $(t,r,s,w_0)$ of separate degrees at most $(4,3,3,1)$. Every off-diagonal has a factor $\sqrt{p_i p_j}$, and the remaining coefficient has degree at most $(4,2,2,1)$ apart from an additional multiple of $e^{2i\theta}$ in entry $01$. That multiple is independent of $w_0$. The principal minors use only its real part and modulus squared, so all radicals and the sign of $\sin(2\theta)$ cancel. Degree accounting around determinant cycles gives separate degrees at most $(4n,3n,3n,n)$ for the leading minor of order $n$. The verifier interpolates its full Bernstein coefficient tensor in exact fractions, cross-checks an off-grid point, rounds every coefficient down, and subdivides the cube until every lower control is positive. The repeated-pair tests reduce to two single-variable degree-six minors and diagonal checks for each of the singleton and its complement. The trace inequalities are exact cubic Bernstein checks. Numerical optimization only supplied the displayed coefficients.

## Dimension four

The same construction also proves projective simulability of every finite ququart POVM at **5669/10000 = 0.5669**. Change the centered overlap factors to $x_{CU}-1/4$. In $h_0$ replace the term $-1$ in the pair-trace sum by $-3/4$ and $-1/9$ in the triple trace by $-1/16$. The full-space mean of each extra term still vanishes conditionally on its reported ray because the proposed projectors now have mean $I/4$.

Apply the three-slot assignment inside the span of the proposals, extended to a three-space if necessary. Let $Q$ be the perpendicular line and $D$ the determinant of the three-ray Gram. Extend the three formulas for their matrices to four dimensions, subtracting one third of the *three-space* trace in each traceless operation, now multiplying that scalar by $I_4$. The induced spare-line scalar of the $X$ effect is
$$
 l_X=h-L(\dot p-2t^2)/3-(2e+f)(2t^2-\dot p)/9-[(Jf_X+2KU)-JU-2Kf_X]/3,
$$
where $\dot p=\sum T_i p_i$ in the coordinate chart from the preceding paragraph, $f_X=(\dot p/2-1/4)^2-(1-t^2)p_0p_1w_0$ and $U=(\dot p/2-1/4)(t^2-1/4)$. In this chart $D=(1-t^2)p_2$. The verifier proves $l_X-\kappa D>0$ pointwise, hence the same inequality for every slot. The total of all three spare-line scalars is $3h$. Conditional on the ternary choice assign its spare line to the three given labels with probabilities $(l_i-\kappa D)/(3h)$. Give the residual probability $3\kappa D/(3h)$ to an independent fresh label sampled with the original $p_i=c_i/4$. The three-space effects remain a trace-one projective mixture. Extending each of its bases by the spare axis and the stated classical response implements a genuine ququart projective strategy.

The exterior-product identity $\mathbb E[DQ\mid X]=(I-X)/8$ follows by contracting the other two independent projectors against their means $I/4$. Explicitly take $X=e_1e_1^*$, expand each cofactor coordinate of the wedge of three columns, and use $\mathbb E[y_j\overline y_k]=\mathbb E[z_j\overline z_k]=\delta_{jk}/4$. Each perpendicular diagonal has two terms of size $1/16$, all off-diagonals vanish. Therefore $\mathbb E[DQ]=3I/32$. The fresh-label reallocation increases visibility by $3\kappa/32$. The fully implemented raw visibility is
$$
 w=c/2-e/4+f/8+3L/8+3\kappa/32 .
$$
To check the scalar part before the fresh-label change, each label's identity coefficient is the one required by completeness: with a proposed ray fixed the expectations of all trace subtractions are independent of that ray by tightness, and the operator expectations consist only of a fixed multiple of that ray and a fixed scalar identity. The new centered star terms add nothing to those means. This yields exactly $D_w(E_i)$.

The recovery proof uses $d=4$, at most 16 contacts,
$$
 R=4/(1-v)-3,\quad B=3(m+j/4),\quad h_*=1/3+9a/4+15b/16+27H/16 .
$$
Every repeated draw has $D=0$, so the fresh-label reassignment leaves the binary extraction unchanged. A repeated draw has signal span at most two. The spare scalar then equals the eigenvalue of the reported effect on the perpendicular to this span inside the three-space, also verified in the binary test. Apply the same trace cubic, substituting $3vu/16$ for $vu/3$ and $1/16$ for $1/9$ in the tangent term. The condition $p_i\le1/4$ follows from $c_i\le1$.

The ten coefficients carry the common multiplier $4999/(5000\cdot10^8)$ and have integer numerators
$$
(-30935636,50435606,157816322,83390998,-64966840,-27151245,1102754,26037970,23658805,70214693).
$$
Here $(m,j,u,T,\kappa)=(2291325,15608491,1575591,2269000,58258998)/10^8$.

Run `python3 -IS check.py` or the included standalone zipapp from any directory. The qutrit leading minors use 17, 42 and 75 accepted rational boxes, and the ququart ones use 30, 33 and 63. The ququart spare-line residual uses 3 further boxes. The same run checks the binary and shared-trace inequalities. These are universal lower bounds. The Hesse benchmark still leaves an unresolved interval in each dimension.

## Why optimizing these coefficients cannot reach the Hesse threshold

A separate exact dual certificate bounds the full ten-coefficient family on the Hesse contact. Give every cost its isotropic trace-one value $(I-P_i)/2$. The weights are $p_i=1/9$, and each distinct pair has squared overlap $1/4$. Allow arbitrary valid coefficients and independent constant recoveries $a_0,b_0$ for the singleton and repeated label on this one overlap, even if no common affine recovery policy has been specified at other overlaps. Let $w$ be this rule's raw visibility. Its residual mean surplus is exactly
$$
 w-v+v\,[h_*/27+8(a_0+b_0)/27].
$$
Indeed the all-identical probability is $1/81$, with mass $3h_*$ on each such draw. The probability of exactly two equal labels is $8/27$. Every removed constant has cost score $-v$. Every coefficient choice that certifies simulation using this residual mean would need the displayed expression to be nonnegative.

At $v=687/1000$ the expression is strictly below $-84304/10^8$ for **every** admissible coefficient choice, hence also at every greater visibility since the remaining probability mass is nonnegative. The file [ceiling_data.json](ceiling_data.json) specifies twelve necessary positivity tests. They evaluate ordinary Rayleigh quotients at rational Gram chart points with real or purely imaginary relative phase, or binary Rayleigh quotients on the Hesse overlap. Each test is affine in the ten coefficients and the two constant recoveries. In the binary tests the squared populations are $(1/4,0,3/4)$; multiplying the third trial-axis entry by $\sqrt3$ makes every Rayleigh ratio rational. The [ceiling checker](ceiling.py) solves the transposed twelve-dimensional linear system exactly, checks strict positivity of all its multipliers, and compares the resulting dual bound with $687/1000$. This cap applies to the specified proof by the residual mean. It permits individual bases of greater score, which do occur on Hesse. A sharper strategy must exploit the differing scores of the distinct triples or use a different joint inequality.
