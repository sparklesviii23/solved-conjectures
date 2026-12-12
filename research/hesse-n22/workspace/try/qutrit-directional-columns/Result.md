# A seven-ray obstruction to simultaneous directional rounding

**Exact negative result.** The [simultaneous column theorem](../qutrit-uniform-columns/Result.md) does not extend to arbitrary positive costs by requiring every column to meet its own bound. There are unit-trace qutrit costs $A_i$ on a seven-ray resolution for which every assigned orthonormal basis has at least one cost $\ge 1/14$. This holds even for three positive trace-one effects summing to $I$, and allows repeated labels. At Hesse visibility $t_H=(1+4\cos(\pi/9))/6$ the per-label threshold is $\alpha=(1-t_H)/3<5/72<1/14$.

This example **admits a basis with total cost below $3\alpha$**. It is consistent with the unrestricted Hesse conjecture.

## 1. Data

Use an orthonormal basis $e_0,e_1,e_2$, a cube root $\omega=\exp(2\pi i/3)$ and $P(v)=vv^*$. Take ray $e_0$ with effect weight $1/9$ and cost $A_0=(I-P(e_0))/2$. There are two groups with $a=1,2$ and $k=0,1,2$. Set

$$
v_{ak}=(2 e_0+3\omega^k e_a)/\sqrt{13},\quad
w_{ak}=(3 e_0-2\omega^k e_a)/\sqrt{13},\quad
A_{ak}=\tfrac34 P(w_{ak})+\tfrac14 P(e_{3-a}).
$$

Each of the six rays $v_{ak}$ has effect weight $13/27$. These effects sum to identity with the first effect. The phases cancel within each group. All costs annihilate their labelled ray. Divide the effect weights by three to obtain the contact probabilities.

## 2. Lower bound on the largest cost

Suppose $T_i\succeq0$ are three effects with trace one summing to identity. Repeating a label costs at least $1-\|A_i\|\ge1/4$ on the two repeated positions together, since the remaining effect is bounded by the identity. Next take two distinct labels from the same group. Write $r=3/4$, $b=1/4$ and $s$ for the modulus of the overlap of their two $w$ vectors. Then $s^2=61/169>9/25$.

After choosing phases, in the normalized sum and difference basis of the two vectors their cost matrices have diagonal entries $r(1+s)/2,r(1-s)/2$ on the common plane and off-diagonal entries $\pm r\sqrt{1-s^2}/2$. On the remaining axis both costs equal $b$. Both matrices dominate the same diagonal matrix with entries

$$
 b,\quad m=r(1-s)/2-\frac{r^2(1-s^2)}{4(r(1+s)/2-b)},\quad b .
$$

Indeed the two plane differences are positive with determinant zero. Since $m\le b$, the summed cost of these two trace-one effects is at least $b+m$. This follows by subtracting the remaining effect from identity. Moreover,

$$
 b+m=\frac{b(rs-b)}{r(1+s)/2-b}\ge 1/7 .
$$

The expression increases with $s$ because $r>2b$, and equals $1/7$ at $s=3/5$.

It remains to consider $e_0$ and one ray from each group. Diagonal phases set both indices to $k=0$. Define

$$
 H=\frac1{1000}\begin{pmatrix}
 -547&-94&-94\\
 -94&0&23\\
 -94&23&0
 \end{pmatrix}.
$$

The leading principal minors are positive for both differences in

$$
 (5/3)A_0\succeq H+0.49I,\qquad A_{10}\succeq H+0.16I .
$$

Interchanging the last two axes proves the same bound for $A_{20}$. The weighted total cost is therefore at least $\operatorname{tr}H+0.49+2(0.16)=0.263>11/42$. The weights sum to $11/3$. In all cases at least one cost is $\ge1/14$.

## 3. Why the total-cost criterion survives

Assign $v_{20}$ itself to label $(2,0)$. Its cost is zero. On the orthogonal plane take the two labels $(1,0),(1,1)$. Use the eigenbasis of the difference of the two compressed costs, assigning its smaller eigenvalue to the first label. In the plane coordinates $(3e_0-2e_2)/\sqrt{13}, e_1$, the two diagonals agree and their off-diagonals differ by a factor of $1-\omega$ up to conjugation. With $x=4/13$ the minimized pair cost is

$$
 r(1-x)^2+bx+rx-r\sqrt{3x}(1-x)<17/100<3\alpha .
$$

This shows directly why a proof of the total inequality can use compensation between positions.

## 4. Replay

The [exact check](obstruction.py) uses rational comparisons, including both principal-minor tests and the upper bound on the achievable total. See the [exact log](exact.log). Run from this directory.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/obstruction.py"
~~~

**Floating-point discovery.** The [search](probe.py) maximizes over frames and cost directions the minimum, over triples of distinct labels, of the lowest possible maximum column cost among balanced effects. For a fixed triple it uses the dual semidefinite program with a separate vector of label probabilities. The log column v means one minus three times this exploratory objective. This quantity cannot give an upper bound on the unrestricted visibility. Several optimization runs reached the iteration cap. The [seven-ray search](n7.log) suggested the two groups. Other run logs are [four](n4.log), [five](five.log), [six](n6.log), [eight](n8.log) and [nine](n9.log). Reproduce with NumPy, SciPy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-operator-moments:../qutrit-parseval-gurvits
python probe.py 5 10 100
for n in 4 6 7 8 9
do
  python probe.py "$n" 5 100
done
~~~
