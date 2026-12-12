# Second moments with five ordinary rays and a pure cost

**Exact identities and negative numerical results.** [zonal.py](zonal.py) adds six [positive kernels](../qutrit-uniform-columns/Result.md#2-a-scalar-polynomial-with-nonnegative-expectation) centered at the pure-cost projector. Here $x,y$ are the squared overlaps of the two ordinary labels with that projector. With features of each ordinary ray depending on its own weight and overlap, sum the positive kernel over all five choices in each of two slots. Relative to the off-diagonal average over 20 pairs, the single-label diagonal average over five slots needs the multiplier $1/4$. The pure-cost trace is one in this normalization.

Fix $s=\sum_i u_i=5/2$ and $B=I-\sum_i u_iP_i$. Write $b=3-s$. Over the 20 ordered pairs the identity
$$
 5\mathbb E[u^2+4uv\operatorname{tr}(XY)]=3-2b+\operatorname{tr} B^2
$$
follows by tracing $(I-B)^2$. Since $B$ has rank at most two and $0\preceq B\preceq I$, $b^2/2\le\operatorname{tr}B^2\le\min(b^2,b)$.

The [rank-one endpoint](z.25.log), the [flat rank-two endpoint](z.125.log) and the [whole purity interval](full.log) all failed to give positive margins at 79313/100000. The [first interval attempt](zfree.log) put nonnegative columns before the signed columns in an assembler requiring signed columns first. Its objective vanished during the rank test. That attempt was invalid. The corrected interval log uses the right order. These tests give no physical upper bound.

Run after setting the numerical environment from [the previous test](Result.md).

~~~sh
for p in .25 .125; do
  MD=min2 S=2.5 IT=48 SAVE=z$p PURITY=$p python zonal.py 8
done
MD=min2 S=2.5 IT=48 SAVE=full python zonal.py 8
~~~
