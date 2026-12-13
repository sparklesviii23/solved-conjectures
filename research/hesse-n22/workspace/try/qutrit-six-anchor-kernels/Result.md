# Conditional two-ray tests with a marked sixth contact

**Floating-point negative results.** For a six-ray resolution with general complementary costs, none of ten searches at $V=0.79313$ found a positive margin. They also miss known sufficient regions. These searches give no upper bound and no counterexample. In particular the [central weight window](../qutrit-six-weight-window/Result.md) and [two marked regions](../qutrit-six-marked-certificate/Result.md) retain their exact proofs.

Let $Z$ be the marked rank-one *contact*, with physical weight $a$. Denote the other five contacts by $P_i$ with weights $u_i$. Sample two distinct other contacts uniformly, write them as $X,Y$ and use $u,v$ for their weights. The cost at the mark is arbitrary on $I-Z$. Conditional on $Z,X$ the mean of $3-u-4v$ is $a$, and the matrix
$$
 W=I-uX-4vY-(3-u-4v)Z
$$
has mean zero. The [first test](marked.py) uses these equations, the six [projected positive kernels](../qutrit-six-pure-support/Proof.md), ordinary weight Bernstein polynomials and the nonnegative principal minors of the residual after subtracting the two ordinary labels and the mark at its lower endpoint. It uses ternary assignments containing the mark. Degree eight missed the two wide intervals [0.85 to 0.9](k9.log) and [0.7 to 0.72](k72.log) for the largest weight. It also missed [nearly equal weights](k51.log) and the [known first marked window](kpos.log).

The [next test](average.py) samples the mark uniformly as well. Swapping the first and marked slots preserves the average. For expressions depending on just these two slots, a single occurrence of the marked weight can be represented by $3-u-4v$ before averaging over the second ordinary slot. For a three-slot expression in which neither of the exchanged weights occurs, the swap works directly. The search uses independent columns of these zero identities. It missed the central window at [degree eight](u6.log) and [ten](g6.log), and the broad weight range $[0.1295,1]$ at [eight](u10.log) and [ten](g10.log).

The [last test](mixed.py) adds Gram matrices on products of degree-six features with $1,u,v,uv$. It missed both the [central](gh6.log) and the [broad](gh10.log) ranges. This experiment still omits independent ternary assignments avoiding the fixed mark within one conditional calculation.

## Reproduction

Run in a separate copy of the workspace with the earlier numerical modules and NumPy and SciPy. On macOS use the following commands in this directory.

~~~sh
source ../qutrit-six-pure-support/environment.sh
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
python sanity.py
bash search.sh
~~~

The [numerical consistency check](sanity.log) evaluates the extra terms on two complex resolutions. It averages over all 120 ordered choices of three labels. At shift zero the largest discrepancy in 331 zero columns per frame was below $3\cdot 10^{-15}$. The 1,228 auxiliary positive blocks per frame had minimum eigenvalue above $-2\cdot10^{-16}$. These diagnostics do not verify a certificate.
