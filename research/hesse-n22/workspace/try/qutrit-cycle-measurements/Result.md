# The exact Hesse threshold on the full cycle of three phase orbits

**Theorem.** Take any integer $m\ge2$, any $x_0,x_1,x_2\in[0,1]$ and any three unit complex numbers $z_i$. Set $\omega=\exp(2\pi i/m)$ and $[u]=uu^*$. Read the coordinate index $i$ modulo three. On an orthonormal basis define
$$
 E_{i,k}=\frac1m\left[\sqrt{x_i}\,e_i+
 \overline{z_i\omega^k}\sqrt{1-x_{i+1}}\,e_{i+1}\right],\qquad 0\le k<m.
$$
These effects sum to identity. At the following visibility, $D_v(E)=vE+(1-v)\operatorname{tr}(E)I/3$ is a mixture of orthonormal basis measurements with classical assignments.

| Phase order | Proven visibility |
|---|---:|
| $m=2$, six labels | $8187/10000$ |
| Every $m\ge3$ | $v_H=(1+4\cos(\pi/9))/6$ |

The [equality proof](Equality.md) shows that the only cycles attaining $v_H$ are Hesse up to a change of basis and relabeling. The bound for $m=3$ is sharp. The choice $x_i=1/2$ and $z_i=-1$ gives Hesse, with the known upper bound. The ternary theorem allows the three latitudes, total group weights and starting phases to differ. In particular it does not require the Weyl–Heisenberg orbit condition. An upper bound for the other phase orders is not asserted.

Three independent axis remainders can also be admitted. Specifically, replace $x_i,1-x_{i+1}$ in the formula by arbitrary nonnegative $B_i,T_i$ with $B_i+T_{i-1}\le1$ and add $(1-B_i-T_{i-1})[e_i]$ at each coordinate. Both this extension and arbitrary classical postprocessings have the $v_H$ guarantee. To prove the extension, split the group sums by diagonal dependence as in the [two-plane theorem](../qutrit-path-measurements/Result.md). Configurations with at most three active groups suffice. If three orbits survive, the coordinate constraints are equalities and give the cycle above. Otherwise at most two edges survive and the two-plane theorem applies. This reduction claims one regular orbit per edge.

This is a restricted qutrit theorem. It leaves unrestricted N22 open.

## Compression and phases

Averaging a labeled basis over diagonal unitaries with entries powers of $\omega$, and shifting labels by the corresponding phase differences, leaves one diagonal triple $D_i$ and one complex coherence per group. The diagonal is summed over its labels. The coherence is the sum of the $i,i+1$ entries multiplied by $\overline{z_i\omega^k}$ for their assigned labels. Indeed the phase difference on any edge is uniform and, conditional on that difference, the other free difference is still uniform. Thus all other off-diagonals vanish apart from adjoints. To get real nonnegative coherences $F_i$, it suffices to realize those complex sums on the positive real axis. One may decrease **each independently** by replacing the reported label by an independent uniform label of the same group with a chosen probability. This preserves its diagonal.

The target has
$$
 D_i=v\big(x_i e_i+(1-x_{i+1}) e_{i+1}\big)+
 (1-v)(x_i+1-x_{i+1})\mathbf1/3,\qquad
 F_i=v\sqrt{x_i(1-x_{i+1})},
$$
where $e_i$ in a diagonal vector denotes the corresponding real coordinate unit. The ten coordinates are mass one, the first two diagonal triples and the three real coherences. Completeness gives the last diagonal.

### Available measurements

* A record marked P uses a [two-plane template](../qutrit-path-measurements/Result.md). Its remaining label goes to the third group and is split uniformly. Its coherence there is zero. Its two other coherences are freely oriented by diagonal phases. A rotation and optional reversal identify the coordinate planes. These records use the same bounds at every order $m\ge2$.
* A record marked D gives two columns to edge $g$ and the remaining column, of prescribed squared moduli $p$, to edge $h\ne g$. Its diagonal sums are $\mathbf1-p$ and $p$. Use the same double and single formulas on those edges. For $m=2$ the two opposite label phases always attain $\sqrt{(1-p_g)(1-p_{g+1})}$ in the double formula.
* A record marked R assigns one column to each edge. List the basis vectors as rows of a real orthogonal matrix $U$. The diagonal triples are their entrywise squares. Put $c_i=|U_{ii}U_{i,i+1}|$. One can simultaneously attain real coherences at least $c_i\cos(\pi/(3m))$ for any three starting phases.

To prove the last claim, first suppose all three products are nonzero. Multiplying the three coordinates by arbitrary phases changes the arguments of the three coherences by any triple of angles of sum zero modulo $2\pi$. Choosing the assigned labels changes their sum by any multiple of $2\pi/m$. Consequently equal arguments for the three coherences can be achieved on a grid with spacing $2\pi/(3m)$ and arbitrary offset determined by the starting phases and the signs of the products. Take the two adjacent grid values about zero. The segment joining the corresponding unit complex numbers meets the positive real axis at radius at least $\cos(\pi/(3m))$, by the distance to the chord. Mix those two labeled bases with the same weights on every edge. If a product vanishes, the remaining arguments can be made zero independently. This proves the claim. In particular a rational lower bound on $\cos(\pi/9)$ suffices outside the central calculation for $m\ge3$.

## Exact central construction

Let $C=\cos(\pi/9)$, $V=v_H$ and $T=3+6V=4+4C$. Thus $T(T-6)^2=24$ and $T>6$. On the entire central cube $[21/50,29/50]^3$, the following seven templates realize the enlarged target at $V$ with
$$
 F_i=V(x_i+1-x_{i+1})/2.
$$
These dominate the required coherences by the arithmetic-geometric mean inequality.

For the first template take a real orthogonal basis with rows the cyclic shifts of $(2,2,-1)/3$. This is an R template with cyclic diagonals $(4,4,1)/9$ and coherences $4C/9$.

For the other six choose an ordered pair of distinct edges $g,h$. Work first with $g=0,h=1$. Let $M$ have columns
$$
 (1,e^{i\pi/3},0)^t,\qquad(1,e^{-i\pi/3},0)^t,\qquad(0,1,1)^t.
$$
Use
$$
 R=MM^*=\begin{pmatrix}2&1&0\\1&3&1\\0&1&1\end{pmatrix},
 \qquad B=(R+(T-3)I)(R+(T-6)I/4)^{-1}.
$$
The exact check gives $BRB=2TI$ with $B$ symmetric, so $BM/\sqrt{2T}$ is unitary. Let $s_i=B_{i1}+B_{i2}$, $p_i=s_i^2/(2T)$ and write the top left two-by-two block of $B$ as $(a,b;c,d)$ in row order. The double and single diagonal triples are $\mathbf1-p,p$. The two coherences attainable for order 3 are
$$
 F=(2ad+ac+bd-bc)/(2T),\qquad J=s_1s_2/(2T).
$$
Indeed, assign phases $e^{\mp i\pi/3}$ to the two conjugate columns and phase one to the last. The first pair may be obtained by a common phase shift of two cube roots. Multiplication and summation of the indicated row products give the formulas.

For clarity, these same bounds hold at **all** orders $m\ge3$. The double formula in the two-plane proof uses a phase separation $2\theta\in[2\pi/3,\pi]$. Its lower bound at the above $p$ must dominate $F$. One direct justification is that the two conjugate columns have equal squared entries in each row. Write $L=\sqrt{(1-p_0)(1-p_1)}$ and $A=\sqrt{p_0p_1}$. The normalized row products have half separation $\phi=\arccos(A/L)$. At order 3 their projected magnitude is at most $L\max(|\cos(\phi-\pi/3)|,|\cos(\phi+\pi/3)|)=L\cos(\phi-\pi/3)$ when $\phi\ge\pi/3$, and always at most $L$. These are exactly the two lower bounds from the double construction. The single coherence remains freely oriented. Cyclic shifts and reversing the two endpoints of the double edge give the other five templates.

[center.py](center.py) works in the cubic field of $T$, verifying the matrix identity and all ten linear equations at each of the eight cube corners. It solves for seven coefficients and checks their signs using rational endpoints for the unique root above six. All coefficients are greater than 0.0045. At the center the six double templates have weight $1/8$ each and the real cyclic template has weight $1/4$. The enlarged target is affine, so convex interpolation proves the full cube statement.

## A finite cover of the cube

For the positive ordered knot set $Q$ in the certificates, including 1 and closed under reciprocals, replace each square root by
$$
 f_i(x)=\min_{q\in Q}\frac{q x_i+(1-x_{i+1})/q}{2}.
$$
Each candidate dominates the square root. The active affine function can change only across the planes $q_j q_{j+1} x_i+x_{i+1}=1$. Together with the six walls these split the cube into convex polytopes on each of which the three enlarged targets are affine at a fixed visibility. Any vertex is the intersection of at least three independent planes. Cyclic shifts and reversing coordinates with the substitution $x\mapsto\mathbf1-x$ preserve the problem, including the envelope by reciprocal symmetry. These symmetries leave 1690 vertex representatives.

For $m\ge3$, two representatives use the central construction. Its arithmetic-mean bound dominates $f_i$ since $1\in Q$. The other 1688 use the [cycle certificate](cycle.gz) and reach at least $79313/100000>V$. For $m=2$, all 1690 use the [binary certificate](binary.gz) at $8187/10000$ or higher. At the requested visibility interpolate the vertex mixtures on each polytope, then reduce each coherence to the actual target by random relabeling within its own group.

Let $Z$ be the zero-visibility target and $U$ the enlarged unit-visibility target. At each vertex solve the linear equations with basis columns, negative coordinate columns on the three coherences (codes $-3,-2,-1$), and one additional column $Z-U$, with right side $Z$. Require nonnegative coefficients and check the coefficient of $Z-U$ is at least the requested visibility. The first equation fixes total basis mass one. The coherence inequalities are realizable by the independent reductions. Excess visibility is removed by mixing with $Z$, obtainable by reporting labels in proportion to trace. These arguments also apply when a target label vanishes.

P records use a rotation, a reflection bit and a two-plane record. D records use the two edge indices and the denominator and numerators of $p$. R records use integer quaternion coordinates to construct a rational real orthogonal matrix. Orthogonality is tested exactly. The resulting columns round radicals down as in the two-plane certificate. The R attenuation uses $0.93969262078<C$ for $m\ge3$ and $\sqrt{3/4}$ rounded down for $m=2$.

## Replay

~~~sh
python3 -IS replay_bin.py
python3 -IS replay.py
python3 -IS second.py
~~~

Only standard Python and the adjacent two-plane folder are needed. [replay.py](replay.py) includes the cubic identity check and uses rational plane intersections and fraction-free elimination. [second.py](second.py) enumerates the mesh by propagating successive edge equations from a wall or solving the three-edge cycle directly. Two distinct coincident-edge constraints force two wall equalities, so this also covers that degeneracy. The second program checks the numerical columns and mixtures with independent decoding and integer minors. Both LP replays give the same minima rounded down to ten places.

| Case | LP representatives | Minimum | Logs |
|---|---:|---:|---|
| Six binary labels | 1690 | 0.8187276334 | [primary](binexact.log), [second](second.log) |
| Order at least three, excluding the two central records | 1688 | 0.7932051929 | [primary and central](exact.log), [second](second.log) |

## Numerical discovery and failures

A [single cyclic basis plus double assignments](demo.log) missed skew latitudes. [Adding real rotations](mix.log) helped, while [requiring equality without relabeling](slack.log) discarded useful strategies. The [first envelope](search.log) missed 35 vertices near the boundary. Adding two-plane templates helped there. A [run missing the correctly oriented cyclic basis](build.log) failed around the center. Including that basis in the library gave the [successful search](center.log). The [six-label search](binary.log) has a distinct certificate with a different angular factor. These logs are floating point. The proof uses only the stored column indices, rational parameters and exact checks.

~~~sh
export PYTHONPATH=../qutrit-path-measurements
python demo.py
python mix.py
python slack.py
python search.py
python build.py
python binary.py
~~~
