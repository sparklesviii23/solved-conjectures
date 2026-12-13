# A rank-two effect of trace at least 0.60 in the six-outcome contact problem

**Exact computer-assisted theorem.** Suppose $B$ has rank two and trace at least $3/5$, and $B+\sum_{i=1}^5 u_iP_i=I$ is a qutrit resolution with rank-one $P_i$. For any positive semidefinite complementary costs $A_B B=0$, $A_iP_i=0$, there is an orthonormal basis with projectors $R_j$ and labels $i(j)$ from the six outcomes such that
$$
 \sum_{j=1}^3\operatorname{tr}(A_{i(j)}R_j)\le
 \frac{20687}{300000}\sum_{j=1}^3\operatorname{tr}(A_{i(j)}).
$$
Repetition is allowed. This is the contact inequality at $0.79313>v_H$. A zero cost or zero effect is immediate by constant assignment or the [five-outcome result](../qutrit-five-outcome-796/Result.md), respectively. Otherwise $A_B$ has rank one. After scaling, write $A_B=Z$ with trace one. The proof also covers any $B$ of the stated trace with such a complementary cost.

The [previous result](../qutrit-six-pure-support/Result.md) covers $s=3-\operatorname{tr}B\le 2.30$. The new intervals extend the upper endpoint to $2.40$. By the [extreme input reduction](../qutrit-pure-cost-exclusion/Result.md#reduction), a failure for six general outcomes would require six rank-one effects or the rank pattern $(2,1,1,1,1,1)$ with $0.1295<\|B\|\le\operatorname{tr}B<0.60$. Both the general six-contact and unrestricted qutrit targets remain open.

## Verification

The [proof](Proof.md) derives the mixed Gram bounds and specifies the use of the earlier analytic reduction. Use the Python 3.10+ standard library with assertions enabled in this directory.

~~~sh
python3 -IS coverage.py
python3 -IS audit.py
python3 -IS observed.py
~~~

| Ordinary sum $s$ | Data | Lower gap in units of $10^{-12}$ |
| --- | --- | ---: |
| 2.30 to 2.33 | [Mixed cost features](cc233.json.gz) | 121652977 |
| 2.33 to 2.38 | [Degree twelve](d1238.json.gz) | 163766542 |
| 2.38 to 2.40 | [Degree twelve](d1224.json.gz) | 81587788 |
| 2.38 to 2.40 | [Second calculation at degree ten](hk24.json.gz) | 6365028 |

The [coverage check](exact.log) verifies 22,238 positive definite matrices including 20 harmonic blocks in the first three files. The fourth gives an additional 6,476, including eight harmonic blocks. The numbers in the table are residual margins in the respective certificates. The [Gaussian rational audit](audit.log) checks 243 normal-vector entries, rejects eight mutations and independently evaluates all 231 mixed Gram entries on each of two inputs. The last replay concerns recorded numerical moments only and is unnecessary for the theorem.

## Diagnosis of the degree-ten failure

**Floating-point search with a rational check of the stored coordinates.** A compressed [dual run near 2.4](obs24.log) with projected costs and conditional matrix tests missed. A physical average must give a nonnegative value on $s_i(u_i-7/16)^2$. In the stored coordinates, restoring both orientations, the moments of $s_i,u_i s_i,u_i^2s_i$ are about $2.36399,1.03554,0.44603$. The square evaluates below $-7/1000$. The exact calculation on the decimal file is in [observed.log](observed.log). It establishes an inconsistency in those coordinates. It does not certify dual feasibility, or identify every possible dual obstruction. A [run near 2.7](obs27.log) passes this particular sign test.

[Mixed weight features](hankel.py) allow the offending square and many others. With the projected-cost terms they yield the fourth certificate. This success concerns the whole new family, and does not isolate a single term as sufficient.

## Discovery and negative results

All searches in this section are numerical only. On macOS, with NumPy, SciPy and the earlier workspace modules, [search.sh](search.sh) lists the commands. Run it in a separate copy after building the scatter module.

~~~sh
source ../qutrit-six-pure-support/environment.sh
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
bash search.sh
~~~

* The cost terms found [the first band](cc233.log) and missed [near 2.4](cc240.log). The larger degree succeeded [from 2.33](d1238.log) and [from 2.38](d1224.log). All final files use numerical corrections to reduce the equality residual, followed by integer packing and rational verification. See [first band](fix233.log), [middle](fixd1238.log), [last](fixd1224.log) and [degree ten](fixhk24.log).
* Restricting $S=\sum u_i s_i$ gave positive estimates on [0 to 3](pc3.log) and [3 to 5](pc5.log) and missed on [5 to 14](pc14.log) near $s=2.4$. These tests do not supply coverage. [Conditional matrix inequalities](matrixcap.py) from $B$, its plane adjugate and the remaining ordinary capacity missed near [2.4](mb24.log) and [2.5](mb25.log).
* The mixed weight search succeeded [near 2.4](hk24.log) and missed [near 2.5](hk25.log). Adding price intervals with conditional mass terms missed near [2.5 at moderate price](hk5.log), [2.5 at high price](hk7.log) and [2.7](hk527.log). The conditional binary inequalities weighted by $h$ and its plane complement missed near [2.5](hh25.log), [2.7](hh27.log) and [2.87](hh287.log). No negative result here proves failure of the contact inequality.
