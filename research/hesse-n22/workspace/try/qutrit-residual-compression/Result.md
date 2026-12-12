# Unrestricted qutrit projective simulation at 763/1000

**Exact computer-assisted theorem.** Every finite qutrit POVM $(E_i)$ admits a mixture of labelled orthonormal-basis measurements giving the effects

$$
 \boxed{ \frac{763}{1000} E_i+\frac{79}{1000}\operatorname{tr}(E_i)I } .
$$

This proves $v_3\ge0.763$. Ranks, labels, traces and phases are unrestricted. The Hesse conjecture at $(1+4\cos(\pi/9))/6$ remains open.

## Replay

The proof requires the [standalone checker](replay.py) and [integer data](v763.gz). The other scripts are diagnostics. Python 3.10+ and its standard library suffice. From this directory use

~~~sh
shasum -a 256 -c SHA256SUMS
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/v763.gz" 763/1000
python3 -IS "$D/masses.py"
python3 -IS "$D/audit.py" "$D/v763.gz" 763/1000
python3 -IS "$D/angles.py" "$D/v763.gz"
python3 -IS "$D/contraction.py" "$D/v763.gz"
~~~

The [exact replay](exact.log) gives

$$
\begin{aligned}
84\delta &= 78995631771/8796093022208,\\
D_3 &= 65217769861964495129/9361576250419707904000,\\
D_4 &= 58435889925198303/47400386078074470400,\\
84\delta-D_3-D_4
&=\frac{14630489648205776057}{18723152500839415808000}>0 .
\end{aligned}
$$

The margin is in certificate units. The [block audit](audit.log) checks the count 5,195 and negative controls. Supplementary diagnostics check the [angular expansions](angles.log) and [signed transfers](contract.log). The [mass test](masses.log) checks the new estimate independently for 3,798 sorted quarter-grid weight vectors, 22 marked exponent patterns and all trace corners by linear maximization. The estimate for continuous inputs is proved below.

## 1. Data and tests

Use the [finite contact reduction and local tests](../qutrit-three-quarters/Result.md), [joint balance of ternary effects](../qutrit-aggregate-bases/Result.md) and [conditional harmonic sums](../qutrit-conditional-harmonics/Result.md) with $V=763/1000$, $\alpha=(1-V)/3=79/1000$ and $R=1/\alpha-2=842/79$. Only the summation bound for the triple residuals changes. All three sources use the same nine-slot convention.

In particular, a failure would give $0\le u_i\le3$, $\sum_i u_i=9$, $\sum_i u_iP_i=3I$, $P_i$ rank-one projections, $A_i\succeq 0$ with $A_iP_i=0$, $s_i=\operatorname{tr} A_i>0$, $M=\sum_i u_i s_i/9$, and $s_i\le R s_j$ for every pair. These inequalities follow using the assignments of a single ray to one label and its complement to another. They include any padded zero-weight slots.

Write $d_{e,i}$ for the cost bound in Section 7 of the three-quarters proof, with the signed effect transfers and additional nonnegative tests just cited. This is the norm bound **after** the correction and the common shift. It is nonnegative. It multiplies the cost trace at the marked slot and the corresponding weight monomial. The earlier product estimate enlarged the sum to all triples and bounded each factor separately. Its [negative margin](legacy.log) for the present file is reproduced by

~~~sh
python3 -IS "$D/../qutrit-conditional-harmonics/replay.py" "$D/v763.gz" 763/1000
~~~

That diagnostic should fail at the last assertion. The integer data are identical in both tests.

## 2. A smaller charge for ordered distinct triples

First $s_i\le RM$ by taking the $u_j/9$ average of the trace-ratio inequalities. The complementary weights give

$$
 3\sum_i s_i=\sum_i u_i s_i+\sum_i(3-u_i)s_i
 \le (9+18R)M. \tag{1}
$$

For a fixed marked label $i$, let $h$ denote its exponent, and let $a\ge b$ be the other two exponents. Put

$$
 U_{ab}(i)=\sum_{j,k\ne i,\ j\ne k} u_j^a u_k^b
$$

with the convention $u^0=1$, including for $u=0$. Each of the following functions $A-Bu_i$ majorizes $U_{ab}(i)$.

| Exponents | $A-Bu_i$ |
|---|---|
| $a=b=0$ | $56$ |
| $a\ge1,\ b=0$ | $7\cdot3^{a-1}(9-u_i)$ |
| $a=b=1$ | $7(81-15u_i)/8$ |
| $a\ge2,\ b\ge1$ | $18\cdot3^{a+b-3}(9-u_i)$ |

The first two rows follow by counting the eight remaining labels, the seven choices of a distinct completion, and $u_j^a\le3^{a-1}u_j$ when $a\ge1$. For the third, delete the diagonal and apply Cauchy–Schwarz on the eight other slots. Then

$$
 U_{11}(i)=(9-u_i)^2-\sum_{j\ne i}u_j^2
 \le \tfrac78(9-u_i)^2\le\tfrac78(81-15u_i)
$$

since $u_i^2\le3u_i$. For the last row,

$$
 U_{ab}(i)\le3^{a+b-3}\sum_{j\ne i}u_j^2(9-u_i-u_j)
 \le18\cdot3^{a+b-3}\sum_{j\ne i}u_j.
$$

Here $u_j(9-u_j)\le18$ for $0\le u_j\le3$.

Consequently $\sum_i s_i u_i^h U_{ab}(i)\le M F(h,a,b)$, where

$$
 F(h,a,b)=
 \begin{cases}
 (3+6R)A-9B,&h=0,\\
 9\cdot3^{h-1}A,&h\ge1.
 \end{cases}
$$

The first line uses (1) and the exact sum $\sum_i u_i s_i=9M$. The second drops the nonpositive term and uses $u_i^h\le 3^{h-1}u_i$.

## 3. Closing the bound

For each sorted weight exponent $e$ let $g_e$ be the number of permutations preserving $e$. For mark $i$ let $F_{e,i}$ use $h=e_i$ and the remaining exponents in decreasing order. As in the original residual estimate, summing over ordered distinct triples and dividing by $g_e$ averages over exactly the representatives of that monomial. Each marked cost sum is bounded by the previous section. Thus one may take

$$
 D_3=\sum_e\frac{1}{g_e}\sum_i d_{e,i} F_{e,i}.
$$

This is implemented by **mass** and **finish** in the checker. The integer convention puts a factor of nine in the correction numerator and divides it out in **finish**. The quartet charge $D_4$ is unchanged. Combining the tests now gives $84\delta M\le (D_3+D_4)M$. This contradicts the displayed positive rational margin because $M>0$.

## Floating-point discovery

The [fit](h763.log) retained iteration 44. The [packing log](pack.log) describes the candidate before verification. A separate trial of finer coefficient rounding alone also failed the old estimate. To reproduce the search in a scratch copy, use the same numerical dependencies and environment as in the [0.762 run](../qutrit-conditional-harmonics/Result.md#floating-point-discovery). Starting from the present directory after setting those environment variables, use

~~~sh
cd ../qutrit-conditional-harmonics
SAVE=h763 IT=60 TOL=2e-7 python spherical.py .763
python pack.py h763.npz k763.gz 4 0 .763 .4 12 10 6
python3 -IS export.py k763.gz v763.gz
~~~

Solver tolerances, rounding choices and numerical convergence do not enter the proof.
