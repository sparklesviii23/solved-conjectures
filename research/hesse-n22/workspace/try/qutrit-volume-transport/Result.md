# Choosing qutrit triples by powers of their Gram determinant

**Numerical evidence.** The contact game with the squared determinant passed the stored frame tests at the Hesse visibility within numerical tolerances. The searches did not give a universal inequality. For the analytic phase-family theorem and a proof that power one fails, see [the exact calculations](../qutrit-sharp-volume-exponent/Result.md).

## Question and method

Let $r_i$ be unit vectors with $\sum_i u_i[r_i]=I$ and $Q_i=I-[r_i]$. Write $D_J=|\det[r_i:i\in J]|^2$ for a three-element set of labels. For a fixed exponent $\gamma>0$, set
$$
 p_J=\frac{D_J^\gamma\prod_{i\in J}u_i}
 {\sum_K D_K^\gamma\prod_{k\in K}u_k},\qquad
 m_i=\sum_{J\ni i}p_J .
$$
The inclusion mass $m_i$ equals $u_i$ at power one by Cauchy–Binet. Higher powers generally change the inclusion masses. For any power, a sufficient contact inequality at $V$ is
$$
 \max_{\substack{A_i=Q_i A_i Q_i\succeq 0\\
              \sum_i m_i\operatorname{tr} A_i=1}}
 \sum_J p_J\min_{\text{ordered basis on } J}
                  \sum_{i\in J}\operatorname{tr}(A_i R_{i,J})
 \le (1-V)/3 .                                                     \tag{1}
$$
In fact, after scaling any complementary costs to this normalization, the average shifted loss is then nonpositive. If all costs vanish no scaling is required. The minimizing bases can depend on the costs.

For each triple, the inner minimum equals the minimum over three positive unit-trace effects with sum $I$ by the [extreme point argument](../qutrit-pure-anchor-envelope/Result.md). [volume.py](volume.py) dualizes it with a traceless Hermitian $Y_J$ and three real $b_{i,J}$. The constraints are $A_i-Y_J-b_{i,J} I\succeq0$ and the objective is the weighted sum of the $b_{i,J}$. The printed visibility is one minus three times this maximum. The code discards probabilities up to $10^{-12}$ and renormalizes. [attack.py](attack.py) differentiates the value including the determinant probabilities and their effect on the normalization. An outer minimization varies the resolution by polar normalization and adds a penalty below weight $0.1295$. The raw visibility is logged separately. [Directional checks](grad.log) show finite-precision variation. Local optimization, termination tolerances, solver statuses and near-singular triples limit the interpretation of the digits.

## Results

[Known tests](known.log) at powers 1, 2 and 4 gave approximately 0.79845221 on the flagged tetrahedron, 0.82861901 on Two-Trine and 0.79312842 on Hesse. [Phased SICs](phases.log) distinguish the exponents. At $t=\pi/9$ the game at power one gave about 0.79016846 and power two gave 0.79879554.

| Label count | Archived frames | Minimum at power two | Optimizer starts | Smallest penalized value at power two |
|---|---:|---:|---:|---:|
| [6](s6.log) | 17 | 0.83245532 | [16](e2.log) | 0.79845223 |
| [7](s7.log) | 17 | 0.84071682 | [10](n7.log) | 0.79845225 |
| [8](s8.log) | 17 | 0.84826781 | [10](n8.log) | 0.79845242 |
| [9](s9.log) | 647 | 0.79312842 | [10](n9.log) | 0.79312843 |

These are all 698 records with six to nine labels in [corpus.npz](../qutrit-interpolation-stress/corpus.npz). The six-label runs preceded the seven-to-nine-label tests. Other six-label searches gave approximately 0.79845221 at [power one](e1.log), 0.79845222 at [power 1.5](e1.5.log) and 0.79675013 at [power four](e4.log). The [saved-frame audit](review.log) checks the identity resolutions, cost constraints, objective values and row counts. On the six-label power-two finalist the fixed polar columns reach only about 0.72474 under the individual compressed-matrix test. The additional freedom of choosing a basis on each triple matters.

The data motivate testing (1) at power two on arbitrary resolutions. Equality on Hesse leaves no slack for a global rounding argument there. Even a failure of (1) would only restrict these probabilities and these assignments.

## Replay

From this directory with NumPy, SciPy, Clarabel and the adjacent modules, run

~~~sh
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python review.py
python volume.py
python attack.py
~~~

The [full numerical sequence](search.sh) overwrites the saved search data. Use a separate copy for it.
