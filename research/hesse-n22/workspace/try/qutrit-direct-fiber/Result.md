# Normal direction and two-ray constraints

## Analytic inequalities

Keep the notation and hypotheses of [the contact reduction](../qutrit-tilted-bands/Result.md), in particular weighted mean trace one. A strict separator loses on every basis. For distinct, noncoincident rays write \(x=\operatorname{tr}XY,\ u=1-x,\ a=\operatorname{tr}(A_iY),\ b=\operatorname{tr}(A_jX)\). Let \(s,t,p,q\) be the traces and probabilities and let \(m\) be the smallest trace. The two compressed costs on the ray plane are scaled projections with traces \(a/u,b/u\) and squared overlap x. Write \(K=(1-2\alpha)s-\alpha t,\ J=(1-2\alpha)t-\alpha s\). Both are positive by binary tests.

Taking the determinant of \(KI-A_i+A_j\) on this plane gives
\[
 a\le K-\frac{K^2x}{K+b}
 \le K(1-x(2r-r^2))+r^2 x b,\qquad 0\le r\le 1 .
\]
The second step follows by completing the square in r. Use the same inequality with the roles reversed. Testing the difference on the normal gives \(u(s-t-K)\le a-b\le u(s-t+J)\).

**Normal bound.** Assign the plane optimally to the pair, with plane score
\[
 G=\alpha(s+t)-Q/u,\quad Q=\tfrac12(a+b-\sqrt{u(a+b)^2+x(a-b)^2}).
\]
Let N be the normal projection, \(w=1-p-q,\ L=1-ps-qt,\ c=(1-\alpha)w-1/3\). Then
\[
 G\le\begin{cases}
 cL/w^2 & c\ge0,\\
 cm/w & c<0 .
 \end{cases}
\]
Indeed for every other k give the normal to k. The full score is negative and \(A_k\preceq s_k(I-P_k)\), so \(G\le s_k(1-\alpha-\operatorname{tr}NP_k)\). After multiplying by \(p_k/s_k\) and summing, \(G\sum_{k\ne i,j}p_k/s_k\le c\) by completeness. The multiplier lies in \([w^2/L,w/m]\), proving the claim. Coincident rays receive zero probability in the plane rule and are handled separately by \(a=b=0\).

## Numerical tests

[Fiber constraints](fiber.py) use supporting lines of Q to relax this bound on sampled overlaps. For fixed overlap the worst violation of an affine inequality plus a nonnegative multiple of Q can be found on a polygon edge by homogeneity of its nonconstant part. On each edge the expression is affine minus the square root of a nonnegative quadratic times a nonnegative constant. The interior candidate is found by differentiating. [Numerical audit](audit.log) compares 180 sampled cases with one-dimensional optimization. [Pilot](pilot.py) includes the planted qubit rule at 81649/100000 from [the sixfold argument](../qutrit-distinct-triples/Sixfold.md).

The [scan](run.log) lost its margin at .74, .745 and .75. [At .735](t.735.log) it returned .001342 with residuals below 2e−7. This is floating point on a finite sample. Unsuccessful local solves are skipped. There is no certified increase here.

## Rotation interpolation

The [earlier tilted score](../qutrit-tilted-bands/Result.md) can be bounded using a second-order covariance term. Write \(g(k,d)=(1-\sqrt u-xk+x\sqrt u\,d)/2\) for the coefficient of a in an affine upper bound on Q. Use the negative tilt for b. Choose a valid tilt at each interpolation node pair and use the mixture of those bounds at the actual traces. Assume nonnegative \(W=H+(\lambda_i+\lambda_j)/2\), with each lambda nondecreasing in its own trace. On the first trace cell \([s_-,s_+]\), hold the other trace and all weight nodes fixed. The difference between the average of \(sWg\) at the endpoints and the actual interpolated trace times the average of \(Wg\) is
\[
 \theta(1-\theta)(s_+-s_-)(W_+g_+-W_-g_-).
\]
Because \(g\ge0\), this is bounded below by
\[
 -\mathbb E[W]\frac{x}{8}(s_+-s_-)
 \max(0,k_+-k_-+\max(0,d_--d_+)).
\]
Use the larger penalty from the two incident cells at each node, and the same method for the second trace. The [implementation](../qutrit-uniform73/tilt.py) uses a nondecreasing signed k. This bound retains more of the tilt than substituting extreme traces everywhere.

**Floating-point negatives.** The [Schur solver](../qutrit-schur/schur.py) eliminates free variables and uses a positive matrix scaling in a predictor-corrector iteration. At .73 a [degree-ten trial](../qutrit-schur/s10.log) reached .010104 on a nine-subdivision grid. [Rounding](../qutrit-uniform73/t73.log) gave a local Gram residual allowance of about 7.17e−7 after scaling. This verifies only a local inequality. [Fitting a full band](../qutrit-uniform73/baseline.log) by the earlier conservative procedure gave −.13573. A [comparison](../qutrit-uniform73/cmp.log) separates sources of loss on grids. Flags 1, 2, 4, 8, 16, 32 respectively add small weights, enlarge overlap domains, widen trace ranges, use the outer polygon, replace the tilt with the old interval bound and impose monotone multipliers. The [degree-twelve trial](../qutrit-schur/s12b.log) also lost its margin on the [new table LP](../qutrit-uniform73/edge.log). A [joint fit](../qutrit-uniform73/c12.log) with the covariance estimate did not achieve a positive result. Failure to find a table does not exclude other proofs. The unrestricted certified bound remains [29/40](../qutrit-joint-envelope/Result.md).

## Replay

From this directory use NumPy, SciPy, highspy and Clarabel. Stored numerical arrays allow comparisons independent of changes in solver trajectories. For the one local integer check alone use the standard library from an empty directory with the absolute paths to cert.py and t73.gz.

~~~sh
export PYTHONPATH=../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
python audit.py
sh run.sh
cd ../qutrit-schur
python schur.py
SAVE=rep10 TARGET=.01 python experiment.py 10 .73 .4 9 30
SAVE=rep12 TARGET=.011 python experiment.py 12 .73 .4 9 23
cd ../qutrit-uniform73
export PYTHONPATH=../qutrit-constrained-traces:../qutrit-joint-envelope:$PYTHONPATH
python make.py ../qutrit-schur/s10.npz rep.gz
python3 -IS cert.py t73.gz
python baseline.py
INSPECT=1 python compare.py ../qutrit-schur/s10.npz 9 23 0 1 2 8 12 20 32 63
python edge73.py ../qutrit-schur/s12.npz 9,9 12,12 12,16
POWER=1.5 SAVE=rep TARGET=.002 python model.py 12 .73 .4 .4 11 12 25
~~~
