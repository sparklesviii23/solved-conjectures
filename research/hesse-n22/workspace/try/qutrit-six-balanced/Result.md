# Six balanced qutrit contacts at 397/500

**Exact restricted theorem.** Let $P_1,\ldots,P_6$ be qutrit rank-one orthogonal projections with $\sum_iP_i=2I$. Let $A_i\succeq 0$ be arbitrary Hermitian costs with $A_iP_i=0$, and put $s_i=\operatorname{tr}A_i$. There is an orthonormal basis with projectors $R_a$ and a labelling $i(a)$, allowing repetition, for which

$$
 \sum_{a=1}^3 \operatorname{tr}(A_{i(a)}R_a)
 \ \le\ \frac{103}{1500}\sum_{a=1}^3 s_{i(a)}.
$$

This is the contact inequality at visibility $397/500=0.794$. It strictly exceeds the Hesse target $v_H=(1+4\cos(\pi/9))/6$. The restriction concerns the resolving weights. It leaves all phases, cost biases and cost ranks free. The argument also covers two explicit neighborhoods below. The unrestricted six-contact problem remains open.

## Exact replay

Use Python 3.10+ without optimization. The first command requires only [replay.py](replay.py) and [slim.gz](slim.gz). The second verifies the extensions and checks that deleting the auxiliary blocks from [low.gz](low.gz) gives the smaller certificate. Remaining commands are audits.

~~~sh
python3 -IS replay.py slim.gz 397/500
python3 -IS tube.py
python3 -IS words.py slim.gz
python3 -IS replay.py low.gz 397/500
python3 -IS audit.py low.gz 397/500 6
python3 -IS angles.py low.gz
python3 -IS contraction.py low.gz
~~~

See [main replay](slim-exact.log), [extensions](tube.log), [word tests](words.log), [original replay](low-exact.log), [negative controls](audit.log), [harmonics](angles.log) and [direct contractions](contraction.log).

## Proof

Assume strict loss on every labelled basis. Write $\alpha=103/1500$, $R=1/\alpha-2$, $M=\sum_i s_i/6$. A zero cost would already give a zero-loss constant labelling. Thus all $s_i>0$. Assigning one column $P_j$ to label $j$ and its complement to $i$ gives $s_j\le R s_i$.

Use the [local tests and word calculus](../qutrit-three-quarters/Result.md), the [pooled ternary correction](../qutrit-aggregate-bases/Result.md) and the [residual bound](../qutrit-residual-compression/Result.md). Here are all changes for the smaller file. Each sum over distinct labels counts ordered tuples unless specified. Each stored integer coefficient is divided by the common file scale.

For a triple with $X=P_i,Y=P_j,Z=P_k$, put

$$
 x=\operatorname{tr}(XY),\quad L=Z+(X+Y-2I)/4,\qquad
 \ell=(\operatorname{tr}XL,\operatorname{tr}YL,\operatorname{Re}\operatorname{tr}XYL).
$$

The first 27 signed coefficients multiply, in order for $h=0,1,2$,

$$
 (2x-1)^h\operatorname{tr}\big[A_i
   (I\ell,\ Y\ell,\ L,\ \operatorname{Herm}YL,\ \operatorname{Herm}YXL)\big].
$$

Here each vector contributes three components. All vanish on summing over $k$ since $\sum_{k\ne i,j} L=0$. The next two multiply $s_i(x-1/5)$ and $\operatorname{tr}A_i(Y-2I/5)$, which sum to zero over $j\ne i$. The final coefficient $\delta$ multiplies $s_i$. Thus the full signed sum is $120\delta M$.

Only the ordinary S, B, R and T tests are required. The first three are the positive cost, binary basis and trace ratio tests. T builds a triple of effects which becomes balanced after the corrections below. All Gram matrices are positive definite by exact symmetric elimination. Each generator product has a nonnegative principal Gram minor as multiplier, including the empty minor. No complementary-frame minor, capacity test, pair kernel or harmonic square is needed in the smaller file.

Give each quartet the common weight $w=(3/2)^4$. Its zero relations are the rank-three identities of the cited word calculus. A transfer with an unused eliminated slot sums over three choices. For a slot occurring once, contract the corresponding projector against $2I-X-Y-Z$. These are exactly the usual weighted contractions at $u_i=3/2$, including the weights of the three retained slots. Substitute the weights **before** averaging over permutations. Every triple now has all six sortings. Channel zero transfers costs. Channels one and two transfer the traceless sum and trace differences of the T effects, keeping the three assigned labels fixed.

In detail, for T effects set $U=\sum_i T_i$, $B=U-I\operatorname{tr}U/3$, $b_i=3\operatorname{tr}T_i-\operatorname{tr}U$. The correction $K_i=-B/3-b_i I/9$ makes their sum a multiple of the identity and makes each trace that same multiple. A common identity shift preserves both conditions. Balanced positive qutrit triples give nonnegative loss by the [three-effect lemma](../qutrit-three-quarters/Result.md). The transferred signed words only enter this linear correction. Channel one is projected to its traceless part and channel two is centered over the marks, as in the [contraction proof](../qutrit-aggregate-bases/Result.md).

The absolute quartet coefficient sums are $e_0,e_1,e_2$ in channel order. The correction residual per assigned effect, before multiplying by $w$, has norm at most $h=4e_1+4e_2/9$. This uses six orders for channel one and two for channel two, and norm at most two for each projection. Adding $hI$ bounds the increment between zero and $2hI$. The ordered count gives a quartet charge of at most $360w(e_0+h)M$. For triples, each marked sum is $120M$, and the six sortings are divided out once. This gives exactly the charge computed by the function **finish**. Thus strict loss implies $120\delta$ cannot exceed the two charges combined. Instead the exact excess is

$$
 42958305476309957683/4552857748294860800>0 .
$$

## Stability with respect to the rays

**Frame sum.** Replace exact balance by $\|E\|_{\rm op}\le 3/200000$, $E=\sum_iP_i-2I$. The conclusion at $397/500$ persists. Write $c_j$ for the scaled signed coefficients numbered from zero. The signed target incurs an additional charge at most $120\|E\|\beta M$, with

$$
 \beta=\sum_{j=0}^{26}|c_j|/4+(|c_{27}|+|c_{28}|)/5.
$$

Indeed the two conditional averages now insert $E/4$ and $E/5$ respectively. All other factors are contractions in operator norm. A closed trace containing a ray is bounded by the same norm.

For channel $r$, let $t_r$ be the sum of absolute scaled transfer coefficients with the eliminated index occurring once. The identity for an absent slot is unchanged. For one occurrence the error is a single insertion of $E$. In channel zero the additional cost is bounded by $120w\|E\|t_0 M$. In the other channels the errors per unordered triple are bounded by $6w\|E\|t_1$ and $2w\|E\|t_2$. The projected correction therefore needs an additional shift $h'=w\|E\|(4t_1+4t_2/9)$. The resulting cost is bounded by $2h'\sum_{|J|=3}\sum_{i\in J}s_i=120h'M$. The [exact check](tube.log) subtracts all three charges and leaves a positive fraction.

**Individual perturbations.** Let $X_i$ be rays within operator distance $d=11/20000$ of the balanced $P_i$, and now $A_i X_i=0$. Take $Q_i=I-P_i$. Apply the balanced theorem to $Q_i A_i Q_i$ of trace at most $s_i$. For a unit vector $v$,

$$
 \|A_i^{1/2}v\|\le\|A_i^{1/2}Q_i v\|+d\sqrt{s_i},
$$

since $A_i^{1/2}P_i=A_i^{1/2}(P_i-X_i)$. The triangle inequality in the direct sum over the three chosen columns gives loss coefficient at most $(\sqrt{\alpha}+d)^2<(1-79313/100000)/3$. The algebraic comparison with $v_H$ uses $t=3+6v$, for which $t(t-6)^2$ is strictly increasing above six and equals 24 at $v_H$.

## Floating-point discovery and unsuccessful searches

Only the integer replay proves the claims. The optional macOS search used NumPy and SciPy with the earlier workspace modules. From this directory use

~~~sh
export PYTHONPATH="../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
COMP=0 COMPLEMENT=0 SAVE=low IT=47 TOL=1e-8 python quartet.py .794 3 8 2 1
python pack.py low.npz low.gz 397/500 3 8 2 1
python -IS tube.py --create
~~~

The search and export logs are [low](low.log) and [packing](low-pack.log). The solver can vary by platform. The following experiments used the same environment.

~~~sh
for spec in '10 2 1' '12 3 2' '14 4 2'; do
  set -- $spec
  SAVE=u$1 python uniform.py .79313 "$@"
done
SAVE=correct3 IT=48 TOL=1e-9 python quartet.py .79313 3 10 2 1
SAVE=correct4 IT=55 TOL=1e-9 python quartet.py .79313 4 12 3 2
COMP=0 COMPLEMENT=0 SAVE=basic IT=47 TOL=1e-8 python quartet.py .794 3 10 2 1
COMPLEMENT=0 SAVE=plain IT=47 TOL=1e-8 python quartet.py .794 3 10 2 1
COMPLEMENT=1 SAVE=rank IT=47 TOL=1e-8 python quartet.py .794 3 10 2 1
COMPLEMENT=2 SAVE=goal IT=47 TOL=1e-8 python quartet.py .794 3 10 2 1
COMPLEMENT=2 SAVE=over IT=47 TOL=1e-8 python quartet.py .80 3 10 2 1
~~~

The [degree 10](u10.log), [12](u12.log) and [14](u14.log) triple searches gave no positive margin. The quartet searches at 0.79313 gave positive estimates [here](correct3.log) and [here](correct4.log), the latter with appreciable residuals. An early scratch calculation substituted the weights after sorting exponents and was discarded. The retained code specializes before sorting. The [basic](basic.log), [plain](plain.log), [rank](rank.log) and [goal](goal.log) runs suggest the extra rank condition helps at 0.794. The [0.80 search](over.log) was unsuccessful. None of these failures implies an upper bound.
