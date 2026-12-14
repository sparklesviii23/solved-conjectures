# A stationary polar basis can still lose

**Exact negative result.** A gradient correction at the polar basis on each independent triple, of any finite size and vanishing for zero gradient, cannot suffice for the sharp qutrit comparison. There are contacts for which every such basis is stationary and strictly loses. A joint tilt wins on these contacts.

For a labelled basis of projectors $R_i$ and positive costs $A_i$, use
$$
 S=\sum_i\operatorname{tr}A_i,\qquad
 L(R)=\sum_i\operatorname{tr}(A_iR_i)-\alpha S,\qquad
 G=\sum_i[A_i,R_i].
$$
When $S>0$, one has
$$
 \min_U L(URU^*)\le L(R)-\frac{\|G\|_F^2}{2S}.
$$
Indeed, for skew-Hermitian $X$ the derivative along $e^{tX}$ at zero is $\langle G,X\rangle_F$. The second derivative is bounded above by $S\|X\|_F^2$. To see this, in each double commutator center $R_i(t)$ at $I/2$ and $iX$ at the midpoint of its spectral range. The norm is at most half the squared spectral diameter of $iX$, hence at most $\|X\|_F^2$. Choose $X=-G/S$ and integrate to time one.

Use [the exact plane-plus-flag instance](../qutrit-fourier-width/Result.md#exact-example), with $A_i=\frac56(L-P_i)+\frac16 F$ on the four plane rays and $A_f=L/10$ for the flag. Every independent triple contains the flag and two plane rays $c e_1\pm s e_2$, after choosing phases. The unitary polar factor of their ket matrix has the two plane columns $(e_1\pm e_2)/\sqrt2$ and the flag column. Thus $R_+-R_-$ is proportional to $P_+-P_-$, so
$$
 G=[A_+-A_-,R_+]+[A_-,L]+[A_f,F]=0 .
$$
Here $L$ in the commutator denotes the plane projection. Every one of these bases gives visibility below $99/125<v_H$. No choice of weights on these triples helps a correction that vanishes at stationarity.

The joint tilt in that example has cost $f(t)=\frac56(s-ct)^2+\frac4{15}(1-t^2)$ with $t=\cos\theta$. In particular $f'(1)=\frac56(1+1/\sqrt3-\sqrt{2/3})-8/15>0$ (use $1/\sqrt3>1/2$ and $\sqrt{2/3}<5/6$). The second derivative in the angle at zero is strictly negative. At $t=7/8$ the visibility exceeds $4/5$ by the [rational check](proof.log).

**Floating diagnostics.** [The scan](scout.log) uses 242 data sets including five phased SICs. For products of contact probabilities times the squared Gram determinant, let $\mathbb E$ denote normalized averaging over independent triples. Columns 0 through 4 are respectively
$$
 \frac{\mathbb E L}{\mathbb E S},\quad
 \frac{\mathbb E H}{\mathbb E S},\quad
 \frac{\mathbb E SH}{\mathbb E S^2},\quad
 \mathbb E(H/S),\quad
 \min H/S,\qquad H=L-\|G\|_F^2/(2S).
$$
Five data sets missed zero in the second column, and one missed it even after taking the minimum. Columns 5 to 9 are exploratory largest eigenvalues of unrestricted quadratic forms on the four real Hermitian coordinates per label. They ignore positive semidefiniteness and cannot certify a counterexample.

Replay from this directory. The first command is rational and the second uses NumPy and SciPy.

~~~sh
python3 -IS ../qutrit-fourier-width/verify.py
python scout.py
~~~
