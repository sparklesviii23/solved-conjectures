# A shorter proof at four fifths

For pure costs a different ending proves the contact inequality at $v=4/5$ whenever there is a mean of norm at most $L=167/250$. It needs no minimization of the qutrit mean and no three-label dilation. [verify.py](verify.py) checks the constants. The [stronger theorem](Result.md) also covers this case.

Start with any admissible mean $\rho$, restrict to its positive support and use the binary test of Section 1. A failure implies the minimum pair amplitude $r$ exceeds $3/5$. Also
$$
 r^2\le\operatorname{tr}\rho^2\le L^2+(1-L)^2<(3/4)^2
$$
by the eigenvalue constraints. If the largest eigenvalue is below $1/2$, the purity is at most $1/2$. Otherwise concentrating the remaining eigenvalues gives the bound.

Use the construction of Section 3 on this pair. Here it suffices to vary the tilt up to $d_*=2r/(1+r)$, where the first two amplitudes vanish. In fact
$$
 A_k^2\ge(2r^2+r-1)/(2r)>1-d_* ,
$$
so the signed third amplitude is positive by this endpoint. Section 4 through equation (4) applies directly to the given mean. Let $D$ bound $z^2$ there. Normalize all projections onto the chosen plane. Every projected pair has amplitude at least $w=(r_0-D)/(1-D)$ for any lower bound $r_0$ on $r$. The projected mean of the original ensemble reweighted by $p_i(1-N_i^2)$ has norm at most $L/(1-q)$.

On a subinterval $[r_0,r_1]$ use the upper endpoint to bound $d_0,z,q$ and the lower endpoint in $w$. The [checker](verify.py) proves the following on each of 300 rational subintervals of $[3/5,3/4]$.
$$
 w^2>1/3,\qquad
 (1-q)\frac{1+\sqrt{(4w^2-1)/3}}2>L .
$$

Indeed any mean of the projected qubits can be expressed using at most four rays by affine dependence. Its purity is at least $(1+3w^2)/4>1/2$. The norm-minimizing mean therefore has a simple top eigenvalue. The derivative condition restricts its support to an affine plane and hence at most three points suffice. Its purity is at least $(1+2w^2)/3$, so its top eigenvalue is at least $(1+\sqrt{(4w^2-1)/3})/2$. This contradicts the preceding upper bound on the projected mean.

~~~sh
python3 -IS verify.py
~~~

[Exact log](verify.log). The additional arithmetic at the end of the script is the Section 6 mixed-cost calculation at this value of $L$.
