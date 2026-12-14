# A seven-ray obstruction to imposing one cost cap on all three columns

Let $[u]=uu^*$ for unit $u$. A possible strengthening of the support-function test at visibility $v$ would say that, for any resolving frame with trace-one contact costs, some ordered triple of labels admits positive trace-one effects $R_1+R_2+R_3=I$ satisfying

$$
\max_{\ell=1,2,3} \operatorname{tr} A_{i_\ell} R_\ell \le (1-v)/3 .
$$

This would allow arbitrary positive rescaling of the costs after the triple has been selected. It fails even at $v=0.784$, including when repeated labels and mixtures of bases on the selected triple are allowed. The actual sum test for N22 passes on the example.

The [earlier directional obstruction](../qutrit-directional-columns/Result.md) uses the same geometry with different parameters and gives a lower bound of $1/14$ on the largest loss. Here the exact optimum exceeds $0.07202$, and the matching upper bound uses a single basis.

## Exact instance

With $\omega=\exp(2\pi i/3)$ and $a=25/81,\ s=37/50,\ h=1-s$ choose the axis $e_0$ and the six rays

$$
v_{jk}=\sqrt a\,e_0+\sqrt{1-a}\,\omega^k e_j,\qquad
j=1,2,\quad k=0,1,2.
$$

Frame weights multiplying the projectors to sum to $I$ are $3/28$ for the axis and $27/56$ for each of the other rays. Use costs

$$
A_0=(I-[e_0])/2,\qquad
A_{jk}=s([e_0]+[e_j]-[v_{jk}])+h[e_{3-j}].
$$

These are positive semidefinite, have trace one and annihilate their own rays. Put

$$
r=\sqrt{1-3a(1-a)},\quad c=\sqrt{(1+r)/2},\quad
d=\sqrt{(1-r)/2},\quad t=\frac{s c d}{s c^2-h}.
$$

The minimum of the maximum column loss over all triples and all allowed effects is exactly

$$
\Gamma=\frac12\left(s d^2+h-\frac{s^2 c^2 d^2}{s c^2-h}\right).
$$

In particular $0.78393206150<1-3\Gamma<0.78393206152$.

## Lower bound on the maximum

* If a label repeats, the sum on its two columns is at least $h$. Indeed their two effects sum to an operator bounded above by identity with trace two, and the two smallest cost eigenvalues sum to at least $h$.
* For two distinct rays on the same arm, rephase them to have overlap $r$. Write them as $c e_+ \pm d e_-$ with orthonormal $e_+,e_-$. Let $X,Y$ be the two diagonal entries of the sum of their effects along $e_+,e_-$. Each is in $[0,1]$. Positivity and Cauchy-Schwarz bound the absolute difference of the two off-diagonal entries by $\sqrt{XY}$. The pair costs at least
  $$
  s(d\sqrt X-c\sqrt Y)^2+h(2-X-Y).
  $$
  This decreases in $X$ since $s d^2<h$. At $X=1$ the minimum in $\sqrt Y$ occurs at $t\in(0,1)$ and is $2\Gamma$.
* The remaining triples consist of the axis and one ray on each arm. Write $M$ for the maximum loss and suppose $M<a$. The axis effect has mass at least $1-2M$ on $e_0$, so one of the other effects has axis mass $u\le M$. Denote its mass on its own outer coordinate by $w$. Positivity gives loss at least
  $$
  s(\sqrt{(1-a)u}-\sqrt{aw})^2+h(1-u-w).
  $$
  Since $s a<h$, its minimum over $w\le1-u$ is at $w=1-u$, then it decreases up to $u=M<a$. Taking square roots in $M\ge s(\sqrt{a(1-M)}-\sqrt{(1-a)M})^2$ gives $M\ge sa/(1+s+2\sqrt{s(1-a)})>\Gamma$.

## Attainment and the actual support test

Take $v_{10}$ and $(\overline g/r)v_{11}$ with $g=a+(1-a)\omega$. Use the above normalized sum and difference $e_+,e_-$ for this pair. Then
$$
b=|\langle e_0,e_-\rangle|^2=a(1+(1-3a)/(2r))/(1-r).
$$

Choose a unit multiple $f$ of $e_2$ with the phase of the $e_0$ coefficient of $e_-$. Use the orthonormal basis

$$
u_\pm=\frac{e_+\pm(t e_--\sqrt{1-t^2} f)}{\sqrt2},\qquad
u_3=\sqrt{1-t^2}e_-+t f.
$$

Assign $u_\pm$ to the first pair and $u_3$ to $v_{20}$. The first two losses are both $\Gamma$. The third is
$$
s\left(\sqrt{(1-a)b(1-t^2)}-\sqrt a\,t\right)^2+h(1-b)(1-t^2)<0.028 .
$$

The total is below $7/40$, hence below $1-v_H$ for $v_H=(1+4\cos(\pi/9))/6$. The low third loss pays for both excesses. The POVM also belongs to the family treated in [the path simulation](../qutrit-path-measurements/Result.md).

## Replay

Run the exact arithmetic independently with Python 3.

~~~sh
python3 -IS verify.py
~~~

The checker bounds each square root by integer squaring on a grid of spacing $10^{-14}$. The geometric reductions are proved above. See [proof.log](proof.log).

The following floating-point discovery steps are optional. The first screen found no violation among 237 archived cases. Adversarial optimization found one in trial 7136, with approximately coincident directions. The reduced seven-ray instance above is independent of optimization tolerances.

~~~sh
. ./env.sh
python3 search.py
python3 -u search.py 3
cp candidate7136.npz rough.npz
python3 -u fine.py 2
python3 axis.py
~~~

These commands use NumPy, SciPy and Clarabel and write candidate files in this directory. The number after a script is its worker count. See [scan.log](scan.log), [search.log](search.log), [fine.log](fine.log) and [axis.log](axis.log).
