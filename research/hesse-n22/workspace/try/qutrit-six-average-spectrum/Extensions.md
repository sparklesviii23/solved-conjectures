# Weighted spectral conditions for seven and eight contacts

**Exact computer-assisted results.** For $n=7$ and $n=8$, let at most $n$ qutrit rank-one projectors resolve $\sum_i a_iP_i=I$ with $a_i\ge0$. Assume $A_i\succeq 0$ and $A_iP_i=0$. Write $s_i=\operatorname{tr}A_i$. If
\[
           \sum_i a_i\lambda_{\max}(A_i)\le c_n \sum_i a_i s_i,
\]
a labelled orthonormal basis $R_b$ exists with
\[
        \sum_b\operatorname{tr}(A_{i_b}R_b)
                \le\frac{20687}{300000}\sum_b s_{i_b} .
\]
Labels may repeat. The visibility is $79313/100000>v_H$. The constants are as follows.

| Slots | $c_n$ | Positive blocks | Exact replay |
|---|---|---|---|
| 7 | $14/25$ | 5,270 | [Data](n7a56.gz) · [Log](n7a56-exact.log) · [Audit](n7a56-audit.log) |
| 8 | $51/100$ | 5,834 | [Data](n8a51h.gz) · [Log](n8a51h-exact.log) · [Audit](n8a51h-audit.log) |

Apply the [six-slot proof](Result.md) with $n$ slots, including the [counting rules](../qutrit-support-descent/Result.md#counting-proof) for this number. For the smaller eigenvalue $h_i$ on the complement use the same split $A_i=h_i(I-P_i)+B_i$. With $t_i=h_i-(1-c_n)s_i$ and $u_i=3a_i$ the hypothesis gives $\sum u_i t_i\ge0$. In each ordered triple $i,j,k$ use $u_it_i+u_jt_j+(n-2)u_k t_k$ times the same nonnegative pair factors as in the six-slot proof. Summing over $k$ gives exactly $(n-2)\sum u_i t_i$ times the factor. The counts include 504 or 630 additional positive Gram matrices and nine multipliers. The signed target in units of $\sum_i u_i s_i/9$ is $3(n-1)(n-2)\delta/2$. After the spectrum, triple and quartet deductions the respective margins are
\[
 \frac{125723068896386828556039928721}{18824328899361168057958400000},
 \qquad
 \frac{601542580849516165270064072809}{115299014508587154354995200000}.
\]
Both are positive. As in the original proof this contradicts strict loss. These are restrictions on costs. The general seven- and eight-contact problems at this visibility remain open.

## Verification

Run the following with the standard library, Python 3.10+ and assertions active. Each invocation of replay.py is sufficient for its row. [Seven-slot substitution checks](n7a56-check.log) and [eight-slot substitution checks](n8a51h-check.log) verify the centered sums on independent finite-field data.

~~~sh
set -e
python3 -IS replay.py n7a56.gz 79313/100000 7 14/25
python3 -IS audit.py n7a56.gz 79313/100000 7
for f in angles checkavg masses contraction
do
  python3 -IS "$f.py" n7a56.gz
done
python3 -IS replay.py n8a51h.gz 79313/100000 8 51/100
python3 -IS audit.py n8a51h.gz 79313/100000 8
for f in angles checkavg masses contraction
do
  python3 -IS "$f.py" n8a51h.gz
done
~~~

**Numerical discovery.** The [seven-slot fit](n7a56.log) gave a positive estimate. The eight-slot runs at [0.51](n8a51.log) and [0.505](n8a505.log) missed in the smaller model. A [higher-degree run with more iterations](n8a51h.log) succeeded at 0.51. None of these numerical signs is a proof. Use the same numerical environment and setup lines as in [Discovery](Result.md#discovery), ending with the inclusion of qutrit-six-orbit, then run in a scratch copy

~~~sh
CONTACTS=7 CAP=.56 IT=60 TOL=1e-7 RAD=2 SAVE=n7a56 python fitavg.py 10 8 6
for v in 51 505
do
  CONTACTS=8 CAP=.$v IT=60 TOL=1e-7 RAD=2 SAVE=n8a$v python fitavg.py 10 8 6
done
CONTACTS=8 CAP=.51 IT=96 TOL=1e-7 RAD=2 SAVE=n8a51h python fitavg.py 12 10 6
CONTACTS=7 CAP=.56 RAD=2 python apack.py n7a56.npz n7a56.raw.gz 4 0 .79313 .4 10 8 6
CONTACTS=8 CAP=.51 RAD=2 python apack.py n8a51h.npz n8a51h.raw.gz 4 0 .79313 .4 12 10 6
for f in n7a56 n8a51h
do
  python3 -IS aexport.py "$f.raw.gz" "$f.gz"
done
~~~
