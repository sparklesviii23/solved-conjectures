# Conditional Hesse averages and a six-contact obstruction

**Exact.** Conditioning the Hesse polar strategy on one designated label gives a scalar formula for all complementary matrix costs. Its weighted sum vanishes on every resolving frame. Requiring the same inequality at every designated label fails already on a six-contact resolving frame with equal weights. The failure holds even if the optimizing basis can omit the designated label. This concerns an attempted proof of the Hesse conjecture. The six-contact frame itself is [simulable](../qutrit-flagged-jung/Result.md) at a visibility strictly above the conjectured constant.

## Conditional identity at Hesse

Write $F=P_k$ for the designated Hesse projector, $H=I-F$, $x_i=\operatorname{tr}P_i F$, $s_i=\operatorname{tr}A_i$, $t_{ik}=\operatorname{tr}A_iP_k$. The costs satisfy $A_i\succeq0$, $A_iP_i=0$. Physical weights obey $\sum_i a_iP_i=I$. At Hesse all $a_i=1/3$. Put
$$
 v_H=(1+4\cos(\pi/9))/6,\qquad \alpha=(1-v_H)/3.
$$
For an assigned basis write $L$ for the sum of $\operatorname{tr}A_i U-\alpha s_i$ over its column projectors $U$ with assigned labels $i$.

Choose uniformly one of the 24 independent Hesse triples containing $k$ and use the polar orthonormalization of that triple with its natural assignment. Then
$$
 \mathbb{E} L=B_k,\qquad B_k=D\sum_i a_i[(1-x_i)s_i-2t_{ik}],
 \qquad 0.0116743507072<D<0.0116743507073.
$$
For **every** resolving frame the same formula satisfies $\sum_k a_kB_k=0$. Indeed $\sum_k a_k(1-x_i)=2$ and $\sum_k a_k t_{ik}=s_i$. Thus a bound $\min L\le B_k$ for each $k$ would have sufficed.

To see the identity, choose a unit vector $f$ for $F$. Phase all the other Hesse rays to have inner product $1/2$ with $f$. They have the form
$$
 v_i=f/2+(\sqrt3/2)\omega_i
$$
for eight unit vectors in the complex plane. These are four antipodal pairs. Choosing a representative of each gives an orthonormal basis of the underlying **real** four-space. For vectors from different pairs the complex inner products are $\pm i/\sqrt3$. One direct verification uses the Hesse list of cyclic shifts of $(0,1,-\xi^j)/\sqrt2$ for $\xi^3=1$, $\xi\ne1$, $j=0,1,2$. Cyclic shifts and diagonal cube roots act transitively. With the designated ray $(0,1,-1)/\sqrt2$, the two other rays with the same zero coordinate project to opposite unit vectors. Each of the remaining six has a unique opposite after projection. Equivalently, for any two other phased rays the inner product is $-1/2$ or $(1\pm i\sqrt3)/4$, with the first choice occurring once per ray. Subtract $1/4$ and divide by $3/4$.

An independent triple containing $k$ uses two different antipodal pairs. Each other label occurs with probability $1/4$. For an ordered triple with column matrix $X$ and Gram matrix $G=X^*X$, the diagonal is one, off-diagonal moduli are $1/2$ and the real cyclic product is $1/16$. The three elementary symmetric functions of its eigenvalues are $3,9/4,3/8$. Write
$$
 T=\sqrt{3+6v_H},\qquad E=3v_H,\qquad R=\sqrt{3/8}.
$$
These are the elementary symmetric functions of the singular values of $X$. Indeed $E=(T^2-3)/2$ and $E^2=9/4+2RT$ reduce to the cubic for $v_H$. The positive sum of singular values is the unique root $T> \sqrt3$ of $(T^2-3)^2/4=9/4+2RT$ by strict convexity on that interval. Cayley–Hamilton gives $G^{-1/2}=(G+EI)(TG+RI)^{-1}$. The diagonal entries of $G^{1/2}$ all equal $T/3$ by the common diagonals of $I,G,G^2$. Thus each polar column has squared overlap $T^2/9=1-2\alpha$ with its ray.

For an assigned label $i\ne k$ and partner $j$, let $Y$ be the line perpendicular to both $v_i$ and $f$. The squared projection of $v_j$ on $Y$ is $(3/8)/(3/4)=1/2$. Only the $j$ coefficient of the polar column $XG^{-1/2}e_i$ contributes on $Y$. Setting $z=T+R$, the inverse cofactor formula gives the squared projection of that column onto $Y$ as
$$
 c_*=\frac{(E-R/T)^2 T^2(z^2/4+T^2/16-Tz/8)}
 {2(z^3-3T^2 z/4+T^3/8)^2}.
$$
Put $D=c_*-\alpha$.

At fixed $i$ and fixed sign of the imaginary inner product there are three possible partners. The sum of their plane vectors is parallel to $i\omega_i$, where $i$ in this product is the imaginary unit. This follows by expanding the unit vector $\sqrt{-1}\,\omega_i$ in the real orthonormal basis above. The three nonzero real coordinates have modulus $1/\sqrt3$ and the sign choice aligns them. The components perpendicular to $\omega_i$ therefore average to zero while the ordered Gram matrix is constant. In particular the averaged compression to $P_i^\perp$ has no cross term between $Y$ and the normalized projection of $f$. Its diagonal entries in those directions are $c_*,2\alpha-c_*$. Thus the conditional expected loss given inclusion of $i$ is $D(s_i-2t_{ik}/(1-x_i))$.

The same three-partner average makes the plane compression of the anchor column diagonal along $\omega_i$ and its complex orthogonal direction. Its two diagonal entries at fixed sign are independent of $i$, since the Gram matrix and the squared lengths of the two projections of $\omega_j$ are fixed. Averaging over the first label $i$ makes this plane compression scalar because $\sum_i|\omega_i\rangle\langle\omega_i|=4H$ for the eight vectors. Its trace is $2\alpha$, so the anchor contributes zero loss. Multiplying the other conditional losses by $1/4=a_i(1-x_i)$ proves the formula.

## Exact obstruction

Use four tetrahedral qubit projectors $P_i$ on a common plane $H$, and two copies of the orthogonal flag $F$. All six physical weights are $1/2$. The designation $k$ now denotes one of the four plane labels, not the flag. In the notation of the [sharp flagged theorem](../qutrit-flagged-jung/Result.md) put
$$
 V=1-3q,\quad p=\sqrt{1-2q},\quad
 g=(1-1/\sqrt3+\sqrt{2/3}/p)/2,\quad b=-4/5,
$$
$$
 \lambda=\frac{1+b-q(2-g)}{V},\qquad \tau=1-g-\lambda .
$$
Use costs $A_i=H-P_i+\tau F$ at the four plane labels and $\lambda H$ at both flag labels. They are positive semidefinite and complementary. For the witnesses $W_i=P_i+bI+gF$ and $W_F=0$, the matrices $W_i+A_i-qs_iI$ are all identical, including the flag labels. Their common trace is $2(1-2q)+2qg+2b$, the supporting bound in the flagged theorem. Consequently the loss with parameter $q$ is nonnegative on every assigned basis. The traces are at most $1+\tau$, so
$$
 L\ge -3(\alpha-q)(1+\tau)>-0.006458.
$$
For the designated plane label $k$, the other three plane labels have $x_i=1/3$, $t_{ik}=2/3$ and both flag summands vanish. Thus
$$
 B_k=D(\tau-1)<-0.009187 .
$$
Every assigned basis violates $L\le B_k$ by more than $27/10000$. [exact.py](exact.py) checks the radicals, support bounds and strict gap with rational enclosures. See [exact.log](exact.log).

~~~sh
python3 -IS exact.py
~~~

## Corrections and numerical tests

Let $b_i=\sum_j a_j(\operatorname{tr}P_iP_j)^2$. A term antisymmetric in $i,k$ can be added inside the summand defining $B_k$ without changing the weighted sum across anchors. A four-coefficient trial adds
$$
 -0.001058 x_i(x_i-1/4)(s_k-s_i)
 -0.023983(x_i-1/4)(t_{ki}-t_{ik})
 +(0.020252+0.018691 x_i)(b_i-b_k)(s_i+s_k).
$$
All three expressions vanish at Hesse. This preservation and the weighted cancellation are exact algebraic properties. The validity of the resulting conditional bound in general is open.

**Floating point.** The search takes the minimum bound over assignments containing $k$ at least once. For fixed rays it maximizes that minimum, minus the proposed correction, over all PSD complementary costs with sum of traces six. It uses a finite list of bases, continuous phase and two-dimensional completion cones, and new bases found by two-column minimizations. A negative numerical optimum provides evidence in favor of the bound for that input. A positive estimate can reflect an incomplete library.

* [Initial scalar correction](weighted.log) worked on a small training set. [Tests near splits](check.log) and [the adjusted scalar rule](simple.16.log) gave positive estimates on further cases.
* The [first exchange fit](potential.log) led to [five possible exceptions](round.log) in 1,824 tests with the rounded coefficients. The [refined fit](refine.log) gave no positive estimate in [2,364 tests](refined.log), including its training examples. This last result used the unrounded fit.
* The listed four-coefficient trial, rounded to six decimal places, left [four](outside0.log) and [two](outside1.log) possible failures in two independent batches of 2,160 tests. [Cuts.md](Cuts.md) proves the original contact inequality by separate arguments on exact versions of all six systems. It gives two additional general exclusions at $79313/100000$.

Optional numerical replay uses NumPy, SciPy, Clarabel and the library in the sibling directory. The supplied [six.json.gz](six.json.gz) has the 25 six-ray inputs before perturbation, including the 17 six-ray atlas entries. The fixed holdout trials can run directly with the final two commands.

~~~sh
export PYTHONPATH=../qutrit-six-adaptive-library
python3 weighted.py
python3 fix.py .16
python3 simple.py .16
python3 potential.py
python3 validate.py round 160
python3 refine.py
python3 validate.py refined 250
python3 outside.py 0 360
python3 outside.py 1 360
~~~
