# Second variation at a universal threshold

**Exact analytic necessity.** Use the [endpoint setup](Result.md), $D(H)=vH+(1-v)\operatorname{tr}(H)I/3$, $x_i=\sqrt{u_i}r_i$, $Y_i=D(x_ix_i^*)$. Pair tuples by summed trace. An assignment means the tuple $R$ of sums of basis projectors for each label, so rotations within a repeated label make no change. Let $\mathcal A$ be the assignments with $\langle G,R\rangle=0$. Mixtures of them with mean $Y$ exist by endpoint feasibility. Denote the set of such probability laws by $\Lambda$.

For any Hermitian perturbation $F$ with $\langle F,R-Y\rangle\ge0$ on $\mathcal A$, form
\[
 q_P(F)=\sup_{\sum_i(z_ix_i^*+x_i z_i^*)=0}
 \left(-v\sum_i z_i^*A_i z_i-2\operatorname{Re}\sum_i z_i^*D(F_i)x_i\right).
\]
The following bound applies if the minimizing assignments are nondegenerate on their unitary orbits, after removing the stabilizers. In particular there are then finitely many of them by compactness. For each such assignment define
\[
 q_R(F)=\sup_{K^*=-K}
 \left(-\tfrac12\langle G,[K,[K,R]]\rangle-\langle F,[K,R]\rangle\right).
\]
The brackets are taken componentwise. Nondegeneracy means the quadratic term being subtracted is positive definite on a complement of the stabilizer. Then
\[
 \boxed{\quad q_P(F)\le
   \max_{\lambda\in\Lambda}\sum_R\lambda_R q_R(F).\quad} \tag{3}
\]
The multiplier condition on the right matters. An individual basis can give a large response yet be unable to receive much mass in a simulation. At a unique mixture the test is a single comparison of quadratic forms on the linear subspace of perturbations with equality on every active assignment.

**Proof.** Fix any tuple $T$ of Hermitian matrices and use the score $G+tF+t^2T$, $t>0$. For any admissible velocities, normalize the columns $x_i+tz_i$ together by left multiplication by $(I+t^2\sum z_i z_i^*)^{-1/2}$. These columns give a valid input POVM. Its depolarized score is
\[
 t\langle F,Y\rangle+t^2\left(\langle T,Y\rangle+
 v\sum z_i^*A_i z_i+2\operatorname{Re}\sum z_i^*D(F_i)x_i\right)+O(t^3).
\]
Indeed $D(G_i)=vA_i$ annihilates $x_i$. The minimum projective score cannot exceed this. In local exponential coordinates centered at each active assignment, the implicit function theorem gives a unique perturbed local minimum with displacement $O(t)$. Taylor expansion and minimization of the quadratic term give its value
\[
 t\langle F,R\rangle+t^2(\langle T,R\rangle-q_R(F))+O(t^3).
\]
Any global minimizer for small $t$ is in these neighborhoods by compactness. Only the active assignments with $\langle F,R-Y\rangle=0$ can contribute at second order. This set contains the support of every member of $\Lambda$. Subtract the common linear term, divide by $t^2$, pass to the limit and optimize over the velocities. This gives
\[
 q_P(F)\le\max_{R\text{ tied}}\{q_R(F)-\langle T,R-Y\rangle\}.
\]
Minimizing over $T$ gives (3) by finite linear programming duality, with the normalization multiplier given by the upper envelope variable.

More generally, without any nondegeneracy hypothesis, define
\[
 L(F,T)=\limsup_{t\downarrow0}\max_R
 \left\{\langle T,Y-R\rangle+
 \frac{\langle F,Y-R\rangle}{t}-\frac{\langle G,R\rangle}{t^2}\right\}
\]
over all assignments. The same input path yields $q_P(F)\le\inf_T L(F,T)$, possibly vacuous. The differential test (3) is not asserted in this generality.

## Numerical diagnostics

[curvature.py](curvature.py) builds both real quadratic forms in Frobenius coordinates for equal-price isotropic games $A_i=(I-P_i)/2$. It uses the maximum-determinant triples and their polar bases as candidate active assignments. It restricts to perturbations tied on all of them and removes common matrix additions. A uniform mixture reproduces $Y$ to numerical precision at the stated visibilities. These are floating-point diagnostics. In particular the code does not establish completeness of an active list or certify an eigenvalue sign.

| Frame | Visibility used | Candidate count | Dimension of mixture freedom | Positive eigenvalues of $q_P-\operatorname{mean}q_R$ | Largest positive eigenvalue |
|---|---:|---:|---:|---:|---:|
| Hesse | .793128414 | 72 | 16 | 0 | — |
| Six icosahedral axes | .866485166 | 10 | 0 | 4 | .144236 |
| Seven harmonic rays | .844875165 | 14 | 0 | 6 | .132157 |
| Four simplex rays | .888888889 | 4 | 0 | 3 | .013271 |

For Hesse the remaining spectrum splits into nine numerical zeros and eight values near $-.041574$. A passing average cannot prove the global theorem. For the other three frames, [paths.py](paths.py) takes the most positive direction, recovers its optimizing input velocity and checks the resulting path independently with the [full labelled-basis SDP](../qutrit-disproof-hunt/full_sdp.py). The estimated fixed-input threshold decreased in all three cases. The SDP often returned AlmostSolved. See [output](paths.log). Signs of eigenvectors and choices inside repeated eigenspaces can vary. The four-ray example shows a roughly linear drop on these scales, so the second-order lower estimate need not capture the leading change in the optimized visibility.

Run from this directory with NumPy, SciPy and Clarabel.

~~~sh
python3 curvature.py
PYTHONPATH=../qutrit-disproof-hunt python3 paths.py
~~~
