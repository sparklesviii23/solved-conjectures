# Problem 5.5 on graphical continuous Lyapunov models

Let the strict edges form a directed acyclic graph. Each vertex has a free self-loop. A directed edge $j\to i$ permits the matrix entry $A_{ij}$. Fix a positive diagonal noise matrix $C$.

Consider the positive definite covariance matrices satisfying

$$
A\Sigma+\Sigma A^\top+C=0,\qquad \operatorname{diag}(\Sigma)=\mathbf{1}
$$

for a Hurwitz-stable matrix $A$ supported on the graph. The unit variances are constraints on the original equation with this fixed $C$.

Which Gaussian conditional independences hold for all these covariance matrices? How do they relate to d-separation?

Carlos Améndola, Tobias Boege, Benjamin Hollering and Pratik Misra, [*Structural Identifiability of Graphical Continuous Lyapunov Models*](https://arxiv.org/abs/2510.04985), Section 5.2, Problem 5.5.
