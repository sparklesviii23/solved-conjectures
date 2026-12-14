# A pure-cost dichotomy and a stronger mixed-cost guarantee

**Exact with rational computation.** Suppose $E_i$ resolve the qutrit identity, $A_i\succeq0$, $A_iE_i=0$. If every cost has eigenvalues $s_i(1-\epsilon_i),s_i\epsilon_i,0$ with
$$
 0\le\epsilon_i\le15187/289000,
$$
a labelled basis has nonpositive shifted loss at $V=.79313$, above Hesse. This improves the [pure comparison](../qutrit-pure-opposite/Result.md), whose direct domination at this $V$ reaches only about .05187. It does not resolve the unrestricted problem.

Use $U=.945$, $K=2.0094$, $w=.812$. For arbitrary positive prices and pure qutrit directions $Z_i$ whose convex hull has minimum purity at most $1/2$, one of the following holds.

* The pure-cost inequality holds at $U$.
* Some triple has $2\le d<K$, $D<(.0094/w)^2$ and $\sum (x_i-\bar x)^2<.017$. Here $x_i$ is the squared overlap opposite slot $i$, $d=3-\sum x_i$, and $D$ is the Gram determinant.

In the second case the individual mixed-cost bounds below work **in expectation** on each slot. This avoids any assumption that the first conclusion can beat the sharp tetrahedral example.

## Proof of the dichotomy

Suppose the first conclusion fails. By the [three-slot test](../qutrit-pure-triple-sharp/Result.md), $x_i>1-U^2>.106$ and $d+w\sqrt D<K$, since $9U^2/4<K$ and $\sqrt{12(1-U)}>w$. Use the [opposite-edge proof](../qutrit-pure-opposite/Result.md) with $u_i=x_i-\bar x$, $q_i=1+u_i$, $V_0=\sum u_i^2$. The same $L\ge1-V_0/7$ follows from $|u_i|\le.596$, $q_i+q_j\ge1.4$, $q_iq_j\ge.4$. Thus
$$
 H_0=K+.04V_0-\sum_{\rm cyclic}(1-x_i)q_j q_k>0,\qquad
 w^2(1-V_0/7)q_1q_2q_3 D\le H_0^2.
$$
The sum subtracted here is $d+(1-d/6)V_0-3u_1u_2u_3$ by expansion. Since $|3u_1u_2u_3|=|\sum u_i^3|\le\max |u_i|V_0/2$ (use the product of the two like-signed deviations, or $ab\le(a+b)^2/4$), a triple with $d\ge2$ satisfies
$$
 (1-K/6-\max|u_i|/2-.04)V_0<K-2.
$$
Using $\max |u_i|^2\le 2V_0/3$ twice gives $\max |u_i|<.107$ and $V_0<.017$.

It remains to exclude $d<2$ on all triples. In this case the two largest active probabilities of a minimum-purity mixture cannot sum to $1/2$ or more if its purity is at most $1/2$. This uses the [pair-conditioned sum in §2](../qutrit-pure-triple-sharp/Result.md) with right side threshold 2, since only $d<2$ enters that sum. A two-point minimum at most $1/2$ would require an orthogonal pair. Thus any subset of at most four rays has minimum purity strictly above $1/2$. A scalar global minimum is impossible since then $\mathbb E d=2$, and a balanced plane reduces to four labels.

Apply [the correlation proof](../qutrit-pure-volume-correlation/Result.md) with $B=.345,H=.44,\ell=.095$. The small-subset checks are in [constants.py](constants.py). For the four-label improvement the minimum exceeds $1/2$ as just proved. In its upper bound for the distinct-draw surplus add $(K-2)\cdot3/8$, using the maximal four-label distinct probability. The resulting bound is still below $6wD_{\min}$. This gives the projection restrictions $b<.44$ and the same lower cut on $f$ for $b\ge .345$. The bound $f\le1/8$ still uses only $d<2$.

Now use exactly the moment identities and subdivision method of [the opposite-edge proof](../qutrit-pure-opposite/Result.md) with new coefficients
$$
 g(x)=5539x-12782x^2+12724x^3-4692x^4,\quad C=1000+7315(d-1.74),
$$
$$
 R=3167-1920d-\sum_i(g(x_i)(\sum x_j-x_i-1)+246x_i^2).
$$
[triples.py](triples.py) verifies $CD\le R$ and $g\le872$. It allows $\sum x_i\ge.9906$ and relaxes the squared Gram constraint by .00009, covering even the interval below one because $.0094^2<.00009$. [scalar.py](scalar.py) uses the Jensen bound with $K,w$ above and the upper bound $3167-1920(1.5+3f)+5232f-738m$ on $\mathbb E R$, where $m=\mathbb E x_i^2$. Every box gives a strict contradiction.

## Turning the second alternative into a basis

Ignore zero effects and take $Z_i$ on a top eigenvector. The [minimum-purity argument](../qutrit-pure-triple-sharp/Result.md) gives the hypothesis. Zero costs win immediately. Use prices $s_i(1-2\epsilon_i)$ in the dichotomy. The first alternative suffices by domination since $(U-V)/(1+2U)=15187/289000$.

Otherwise take the plane of the pair with largest squared chordal distance $1-x_i\ge2/3$. The third direction has squared normal component $h\le3D/2<.00021$. Normalize its plane projection. Each squared overlap changes by at most $\sqrt h<.015$ by the projector norm. For the resulting three qubit directions write $d_i$ for the opposite squared chordal distances, $s=\sum d_i$. We have
$$
 .54<d_i<.793,\quad 1.97<s<2.04,\quad \sum(d_i-s/3)^2<.024 .
$$
For the variance use the triangle inequality after centering, with perturbation norm at most $.015\sqrt2$.

The qubit Bloch vectors $n_i$ have Euclidean side lengths $2\sqrt{d_i}$. Their triangle is acute since $2d_i<s$. Its circumcenter $c$ has barycentric coordinates
$$
 \beta_i=\frac{d_i(s-2d_i)}{s^2-2\sum d_j^2}.
$$
This follows by equating squared distances. The denominator equals $s^2/3-2\sum(d_i-s/3)^2$. The numerator decreases in $d_i$ across this range, so $.2<\beta_i<.417$. The center is the projection of zero onto the affine plane of the triangle. Thus the circumradius $r$ satisfies $r^2=1-|c|^2\ge 1-|\sum n_i/3|^2=4s/9$, giving $r>.935$.

Use in the qubit plane the three effects of traces $2\beta_i$ with Bloch vectors $-(n_i-c)/r$. Their sum is the plane identity. Complete their two orthonormal rows of ket components to a three-by-three unitary. Randomize the sign of the last row, giving average column projector $R_i$ equal to the planar effect plus $1-2\beta_i$ times the normal projector. Then $\|R_i\|\le.834$ and $\operatorname{tr}Z_iR_i\le a=.834\cdot .0325+.00021$. In fact the planar state overlap is $(1-r)/2$, and the normal contribution is at most $h$. If $W_i$ is the other positive eigendirection,
$$
 \operatorname{tr}(A_iR_i)/s_i
 \le (1-2\epsilon_i)a+.834\epsilon_i<(1-V)/3
$$
by $Z_i+W_i\preceq I$. Some choice of sign wins in total.

## Replay

Run `sh replay.sh` here under Python 3.10+ and compare [proof.log](proof.log). The first call replays the prior proof and shared moment checks. [Discovery](discover.py) is an optional SciPy and NumPy grid LP run by `python3 discover.py` ([floating log](discovery.log)).
