# Four simultaneous columns from any ququart SIC

**Exact with rational computation.** Let $v_i$ be sixteen unit vectors in $\mathbb C^4$ with squared inner products $1/5$ between distinct vectors. No group action is assumed. There exist four distinct labels and an orthonormal basis $u_j$ satisfying
$$
 |u_j^*v_{i(j)}|^2\ge(1+3\cdot .7825)/4\quad\text{for all four slots}.
$$
With a possibly different selection, the **sum** of the four squared fidelities is at least $1+3\cdot .7832$.

Thus contact costs $A_i=s_i(I-v_iv_i^*)$ of arbitrary nonnegative prices admit a winning labelled basis at .7825, above the flagged Hesse benchmark. Equal prices allow .7832. These are restricted score theorems. Neither the simulation of arbitrary ququart measurements nor arbitrary anisotropic costs on a SIC follow. The proof uses the fixed pair overlaps and second moment of every SIC, independently of numerical results for specific examples.

## Two nested selections

Write $P_i=v_iv_i^*$. Their mean is $I/4$ and the mean of $P_i^{\otimes2}$ is the symmetric projection divided by ten. Indeed the two means have trace one and squared trace moments $1/4,1/10$ by direct summation, saturating the rank bounds. Consequently a uniform ray $v$ gives
$$
 \mathbb E(v^*Bv)(v^*Cv)=(\operatorname{tr}B\operatorname{tr}C+\operatorname{tr}(BC))/20 .
$$
Each distinct triple Gram determinant lies between $.4\pm2/(5\sqrt5)$ by expansion. With a fixed pair the determinant is $.8$ times the squared projection of the third ray onto the orthogonal two-plane. The fourteen remaining values have sum $6.4$ and sum of squares $3.072$ by the two moments. The maximum triple determinant $z$ is therefore in $(.5075,.579)$. Otherwise all fourteen values are between .2211 and .5075, and their square sum is maximized at two lower endpoints, eleven upper endpoints and one intermediate value. This follows by pushing any two interior entries apart. The maximum is strictly too small by [verify.py](verify.py).

Fix a maximizing triple, put $S$ equal to the sum of its projectors, $N$ the projector onto its normal line and $B=3S-S^2$. For a fourth uniform ray put $y=v^*Nv$. The new four-column Gram matrix has elementary symmetric coefficients
$$
 4,\quad 4.8,\quad z+1.44+e,\quad zy
$$
for distinct labels, where $e=.96-v^*Bv$. Indeed the third coefficient is $z+2.4-v^*(3S-S^2)v$ by the rank-one update, valid even with repeats. The sum of the three new face determinants is $1.44+e$. As $\operatorname{tr}B=4.8$ and $NB=0$,
$$
 \mathbb E y=1/4,\quad \mathbb E y^2=1/10,\quad \mathbb E ye=0.
$$
Hence some fourth choice with $y>0$ has $y\ge .4-.26 e$. Fix it for the simultaneous bound. We have $-.777\le e\le3z-1.44$. Each face determinant is at least $1.46zy$. In fact the missing vector has squared projection onto that face's span at least $.6/(1+2/\sqrt5)$, by the three overlaps and the row-sum operator norm bound on the face Gram. Multiply the complementary squared projection by the face determinant to get $zy$.

## Weighted four-column test

Let $V$ contain these four rays. For any nonnegative weights $w_i$ we prove
$$
 \|V\operatorname{diag}(w)\|_*^2\ge T=\tfrac{1+3\cdot .7825}{4}(\sum_i w_i)^2 .
$$
Here the nuclear norm is the sum of singular values. This proves the simultaneous statement. Indeed minimize the norm for weights summing to one with each weight at least $\epsilon>0$. At an interior coordinate relative to this lower bound, the derivative equals a common value by weight transfers. At bound coordinates it is at least that value. These derivatives are the nonnegative assigned amplitudes in the polar basis, since the invertible matrix has a unique unitary maximizing the real trace pairing. By homogeneity and derivatives at most one the minimum is at most that common value plus $4\epsilon$. Pass to a convergent subsequence of bases as $\epsilon$ tends to zero.

Write $E,B_2,B_3,R^2$ for the elementary symmetric coefficients of the squared singular values. With $r=\prod w_i$, $D=zy$, and $\delta_i$ the determinant of the face opposite $i$, these are
$$
 E=\sum w_i^2,\quad B_2=.8\sum_{i<j}w_i^2w_j^2,\quad
 B_3=\sum_i\delta_i\prod_{j\ne i}w_j^2,\quad R=r\sqrt D .
$$
Put $A=(T-E)/2$. The claim follows immediately if $A\le0$ or $A^2\le B_2+6R$, by squaring the sum of pairwise products of singular values. Otherwise it suffices to show
$$
 F=4T(B_3+2AR)-(A^2+2R-B_2)^2\ge0 .
$$
Indeed $-16F$ is monic in $T$ of degree four with roots the squared signed sums of singular values with an even number of minus signs, modulo overall sign. For each such signing the pair sum is $A$ at its root. The triple sum squared is $B_3+2AR$, and twice the signed sum times the triple sum is $A^2+2R-B_2$. This proves the factorization first for distinct generic roots, then by continuity. The largest root is the desired squared norm.

Replace $D$ in $R$ by $D_0=z(.4-.26e)>.16$. This suffices since the derivative of $F$ with respect to $R$ is $8TA-4(A^2+2R-B_2)>0$ throughout the remaining case ($T\ge2A$, $6R<A^2$). Order the weights decreasingly, $w_i=\sum_{j\ge i}X_j$, $X_j\ge0$. [columns.py](columns.py) certifies positivity for nonzero weights of
$$
 F(D_0)+M(B_2+2.4r-A^2)-NA ,
$$
where $M,N$ are explicit nonnegative-coefficient forms of degrees four and six given in the checker. The added terms are nonpositive in the remaining case.

For clarity, the checker splits pairs of variables in zero-based order $(2,3),(1,3),(0,3)$. Each split covers both orders by substituting $X_i=u_i+u_j/2,X_j=u_j/2$ or reversing the roles. Every degree-eight coefficient is a positive multiple of
$$
 a+b\sqrt{D_0}+cD_0+\sum_i W_i\delta_i,
$$
with $c\le0$ and $0\le W_1\le\cdots\le W_4$. For a lower bound place the largest face $z$ first, then the remaining three in decreasing order by rearrangement. Their sum is $m=1.44+e$. The smallest is at least $\max(1.46D_0,m-2z)$ and the two smallest sum to at least $\max(2.92D_0,m-z)$. Summation by parts gives exactly the bound in the script. Interval subdivision in $z,e$ checks all coefficients with outward rational bounds including the square root.

## Extra gain for the sum

Return to the random fourth choice. For distinct labels let $T=4(1+3\cdot .7832)$, $A=(T-4)/2$, $r=\sqrt{zy}$. If every choice with $y>0$ misses the nuclear norm target, the same monic polynomial gives
$$
 e<f(r)=(A^2+2r-4.8)^2/(4T)-2Ar-1.44-.5075 .
$$
This decreasing function and $e\ge-.777$ imply $y<.6$. Also
$$
 y+.22e-.032e^2<.4-.0027 .
$$
For $r\le.30$ use $e\le.30$ directly. Otherwise use $y\le r^2/.5075$ and substitute $f(r)$ for $e$ since $f(.30)<3$ and the quadratic is increasing up to 3. The resulting univariate sign is checked on hundredths by exact degree-four Bernstein coefficients.

But $\operatorname{tr} B^2=288/25-6z$ by the cubic with coefficients $3,2.4,z$ for the nonzero spectrum of $S$. The three repeated choices have $e=z-1.44$ each. The two moments thus give
$$
 \mathbb E[e^2\mathbf1_{\rm distinct}]
 =-3z^2/16+6z/25-27/625\le.0336 .
$$
Multiply the last strict inequality on $y,e$ by $y$ and average. This requires $.0027/4<.032\cdot.6\cdot.0336$, impossible. The polar basis of the winning matrix gives the claimed sum by Cauchy–Schwarz.

## Replay

Run both commands from this directory under Python 3.10+ and compare with [proof.log](proof.log).

~~~sh
python3 -IS verify.py
python3 -IS columns.py
~~~

[Discovery](discover.py) is a separate floating-point LP for the multipliers with NumPy, SymPy and SciPy. Run `python3 discover.py` for the [log](discovery.log). The two verification scripts require only the standard library.
