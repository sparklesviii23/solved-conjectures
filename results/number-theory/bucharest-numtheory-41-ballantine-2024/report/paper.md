# Log-concavity after normalization

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-41-ballantine-2024/report) · Proposed proof

## Abstract

Let $E(n,j)$ be the sum of the $j$th elementary symmetric polynomial over all partitions of $n$, and let $p(n)$ be the partition number. The proposed inequalities give log-concavity in $n$ for $E(n,j)/p(n)$ at $n\geq1$ and for $E(n,j)/(np(n))$ at $n\geq2$. The proof uses a binomial comparison, a uniform Fourier estimate and a separate bound for small $j$. Directed interval computations cover the finite ranges specified in the paper.

## Introduction

### The problem

For each partition, multiply the parts in every possible selection of a fixed size and add the products. This paper studies how the resulting averages change between neighboring integers. Analytic estimates handle large indices, and interval arithmetic checks the remaining finite ranges.

### Method

The three ranges correspond to a fixed number of selected parts, an intermediate number and a positive fraction of the total. The useful estimates differ in these ranges. Their overlap must cover every integer pair before the finite checks can complete the argument.

## Statement of the inequalities

For every integer \(j\ge1\) let \(E(n,j)=\sum_{\lambda\vdash n}e_j(\lambda)\), with a separate variable for each part occurrence and \(e_j=0\) if there are fewer than \(j\) parts. Write \(p(n)\) for the number of partitions, including \(p(0)=1\). In [Ballantine, Beck and Merca, Conjecture 5](https://arxiv.org/abs/2408.13346) both inequalities hold on their domains:

* \(E(n,j)/p(n)\) is log-concave at all integers \(n\ge1\).
* \(E(n,j)/(np(n))\) is log-concave at all integers \(n\ge2\).

In the second assertion the printed \(n=1\) would evaluate a ratio \(0/0\). If a value at zero is wanted, extend by 1 for \(j=1\) and 0 otherwise. This also gives log-concavity at 1. The arguments do not use any assumption about a quotient at zero.

The first assertion follows from the second at \(n\ge2\), since \(n^2>n^2-1\). At \(n=1\) the left neighbor of the first sequence vanishes. For \(j=1\), \(E(n,1)=np(n)\) and for \(j\ge n\) the left neighbor vanishes. For \(2\le j<n\) all three terms are positive. The argument proves the strict inequality
\[
  Z(n,j)=\frac{E(n-1,j)E(n+1,j)}{E(n,j)^2}
       \frac{p(n)^2}{p(n-1)p(n+1)}\,\frac{n^2}{n^2-1}<1.       \tag{*}
\]
The proof includes the finite calculations described below. No estimate for fixed \(j\) is used with a threshold left implicit.

| Cases | Proof |
|---|---|
| \(n\le8000,\ 2\le j<n\) | [finite.c](finite.c) with the argument below |
| \(n\ge8000,\ n/5\le j<n\) | [Binomial mixture](large.md) |
| \(n\ge8000,\ 16\le j\le n/5\) | [Fourier inversion](fourier.md), including the [uniform cycle estimate](cycles.md) |
| \(8000\le n\le25600,\ 2\le j\le15\) | [columns.c](columns.c) |
| \(n\ge25600,\ 2\le j\le15\) | [Collision bound and additional Fourier check](deficit.md) |

The estimates for the Fourier step use [Rademacher's series](https://isa-afp.org/entries/Rademacher_Series.html) and the [Dedekind eta transformation](https://mathworld.wolfram.com/DedekindEtaFunction.html). The same proof gives [Conjecture 4](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-numtheory-40-ballantine-2024/report/paper.md).

## The two finite certificates

Multiply \(\prod_{k\ge1}(1-(1+ky)q^k)^{-1}\) one factor at a time through the highest required row, storing the coefficient of \(q^n y^j\). To introduce \(k\), add \(E(n-k,j)+k E(n-k,j-1)\) to the current entry, with \(n\) increasing. This uses the already updated lower row, allowing arbitrarily many copies of \(k\). Negative indices have value zero. Initially only the entry \((0,0)\) is 1.

[columns.c](columns.c) uses this recurrence without rescaling and [finite.c](finite.c) uses five bands to keep the entries within range. In one band, define
\[
       G_n=\lfloor an/128\rfloor,\quad F_j=\operatorname{trunc}(bj/128),
       \qquad f_{n,j}=2^{-G_n-F_j}E(n,j).
\]
Here \(a>0,\ b\) may have either sign, and truncation is toward zero. The two multipliers for \(f_{n-k,j}\) and \(f_{n-k,j-1}\) are
\[
        2^{G_{n-k}-G_n},\qquad k\, 2^{F_{j-1}-F_j}\,2^{G_{n-k}-G_n}.
\]
The negative row exponent is \(-\lfloor ka/128\rfloor-i\) with \(i=0\) or 1. When \(\lfloor ka/128\rfloor>1000\), the program encloses the row factor between 0 and \(2^{-1000-i}\). Otherwise both multipliers are exact, since the column correction lies between \(-8\) and 8, \(k\le8001\) and the significands are small integers. In either case all operations preserve positivity.

The columns used form \(0\le j\le J\), restricted by \(n-j\le D\). Each predecessor has column at most \(j\) and row minus column at most \(n-j\). Thus the truncation is closed, no \(k>D+1\) can contribute, and \(j>n-k+1\) contributes nothing. In a band \(\mathrm{low}\cdot n\le100j<\mathrm{high}\cdot n\), one has \(J=\lfloor(8000\cdot\mathrm{high}-1)/100\rfloor,\ D=8001-80\cdot\mathrm{low}\). This encompasses both neighbors. The program checks these bounds and requires the count of all interior pairs over its consecutive bands.

Both programs use strict IEEE binary64 with rounding upward and store an upper endpoint and the **negative of the lower endpoint**. With the positive multipliers, directed addition and multiplication enclose the exact result. The lower update for a factor bounded below by zero simply adds zero. Rounding direction is checked and the scaled program also checks gradual underflow. The upper endpoint of \(Z\) is computed by positive ratios with upper numerators and positive lower denominators. In [finite.c](finite.c) the product for the two \(E\) ratios is rescaled by \(2^{G_{n-1}+G_{n+1}-2G_n}\), and \(p(n)\) is computed separately with no rescaling. Every strict comparison uses the unrounded binary result of these directed bounds, independent of the diagnostic printed digits. A failed bound or assertion invalidates the run.

[finite.log](finite.log) records **31,988,001** interior pairs. [columns.log](columns.log) records **246,414** checks, including the shared boundary at \(n=8000\).

## Verification and scope

Run the following from the directory of this note with Clang supporting strict floating-point arithmetic, Python 3, MPFR and GMP. Adjust the two search paths for a non-Homebrew install. Do not define NDEBUG.

~~~sh
set -e
cc -O3 -ffp-model=strict finite.c -lm -o /tmp/bc_finite
/tmp/bc_finite
cc -O3 -ffp-model=strict columns.c -lm -o /tmp/bc_columns
/tmp/bc_columns
python3 -I deficit.py
for test in cycles margin large
do
  c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib "$test.cpp" -lmpfr -lgmp -o "/tmp/bc_$test"
  "/tmp/bc_$test"
done
~~~

An earlier single rescaling of the finite triangle gave an inconclusive enclosure. A fixed-\(j\) collision estimate alone also loses uniformity as \(j\) grows. The present argument uses the one-part mixture for high \(j/n\) and a conditional variance estimate for the central Fourier integral, including when \(j\) is proportional to \(\sqrt n\). It is a computer-assisted proof proposal. The main independent review priorities are the one-cycle analytic tail bounds, the conditioning step in the Fourier estimate and signs in all directed comparisons.

## Large numbers of selected parts

For \(n\ge8000,\ n/5\le j<n\), the argument proves inequality (1) of [the Fourier note](fourier.md). This argument separates the parts equal to one. The binomial comparison below uses the mass of **all non-one parts**, avoiding a cutoff depending on the number of parts of a residual partition.

Put \(d=n-j,\ q=d/n,\ p=j/n\). Here \(p\) without argument is a proportion. Write \(w_{Z,i}\) for the sum of \(e_i\) over partitions of \(Z\) with all parts at least two. Thus \(i\le Z/2\), and set \(m=Z-i\). Completing by ones gives
\[
   E(n,j)=\sum_{m\le d,\ i\le j} w_{Z,i}{n-Z\choose j-i}.        \tag{1}
\]
Include the empty partition with weight 1 at \(i=0\). Use probabilities proportional to these summands, denoting expectations by \(\mathbb E_*\). Let \(\nu\) be the contribution in (1) for \(n+1\) of the additional indices \(m=d+1,\ i\le j\), divided by \(E(n,j)\). On the existing terms the adjacent binomial ratios are
\[
        h=\frac{n+1-Z}{d+1-m},\qquad g=\frac{d-m}{n-Z}.
\]
Take \(g=0\) at \(Z=n\). Let \(G=(n+1)/(d+1), X=h/G\). Then \(g\le1\) and
\[
 \frac{E(n-1,j)E(n+1,j)}{E(n,j)^2}
 \le 1+\mathbb E_*[1/X]\,\mathbb E_*[(X-B)^2/X]
           -\frac{\mathbb E_*X\,(j-\mathbb E_*i)}{n(d+1)}+\nu          \tag{2}
\]
for any real \(B\). Indeed the ratio is \(\mathbb E_*g(\mathbb E_*h+\nu)\), with \(1/h-g\ge(j-i)/(n(n+1))\), also at the exceptional point. The inequality for the other term follows by expanding the square and using \((1-B\mathbb E_*[1/X])^2\ge0\). This is a weighted binomial mixture inequality.

By (2) of [fourier.md](fourier.md), the desired bound follows if
\[
 n(d+1)\left(\mathbb E_*[1/X]\mathbb E_*[(X-B)^2/X]+\nu\right)
             +.66\sqrt n <\mathbb E_*X\,(j-\mathbb E_*i).           \tag{3}
\]
Indeed \(1-Q\le 2(1-\sqrt Q)\) and \(d+1\le n\). It follows that \(X\ge(d+1)/(n+1)\ge q\), and \(X\ge1\) if \(j>d\), since \(i\le Z/2\). For \(B=1+c/(d+1)\) the identity used below is
\[
 n(d+1)(X-B)^2/X=
 \frac{n(n+1)}{(n+1-Z)(d+1-m)}
   \left(pZ-i-c+\frac{cm}{d+1}-\frac{pZ}{n+1}\right)^2 .              \tag{4}
\]

### Very few missing parts

For \(q\le .05\), take \(c=0\). Let \(a_m=\sum_i w_{m+i,i}\). Its series is \(\prod_{k\ge2}(1-x^k-kx^{k-1})^{-1}\). At \(x=1/4\) the sum of the subtracted terms in the factors is \(31/36\), so the product of the denominators is at least \(5/36\), and \(a_m\le10\cdot4^m\).

The ratio of the binomial in (1) to \({n\choose j}\) is \((d)_m(j)_i/(n)_{m+i}\le q^m\) with falling factorials. The term of index zero alone gives the lower bound \(E(n,j)\ge {n\choose j}\). Since \(Z\le2d\), (4) is at most \(1.12\,m^3/q\) for \(m\ge1\), using \(0\le j Z/(n+1)-i\le m\) and \(d/(d+1-m)\le m\). Its expectation is below 202 by summing \(1.12\cdot40\sum_{m\ge1} m^3(.2)^{m-1}\), and \(\mathbb E_*i<4\) by the same coefficient bound. Further, \({n\choose j}={n\choose d}\ge q^{-d}\) gives \(\nu\le10\cdot4^{d+1}q^d\), hence \(n(d+1)\nu\le160d(d+1)(.2)^{d-1}\le320\). These estimates and \(X\ge1,\ j\ge.95n\) imply (3).

### A comparison law for \(.05\le q\le.8\)

Use the unrestricted probability measure proportional to \(w_{Z,i} p^i q^m\), with normalizer
\[
                  H=\prod_{k\ge2}(1-v_k)^{-1},
           \quad v_k=q^{k-1}(q+kp),\quad r_k=kp/(q+kp).
\]
Here \(v_k<1\) by the binomial expansion of \((p+q)^k\). The number of parts of each size \(k\) is independent geometric on the nonnegative integers with mean \(u_k=v_k/(1-v_k)\). Given these multiplicities, each copy is marked independently with probability \(r_k\), and \(i\) counts the marks. Use \(\mathbb E\) for this law and take \(c=\mathbb E(pZ-i)\). Bounds are given by the table. The first row is used through .49 and the second from .49, giving a little overlap.

| \(q\) range | \(\sqrt{\mathbb E Z^2}\le z\) | \(\mathbb E i\le I\) | \(0\le c\le C\) | \({\rm Var}(pZ-i)\le V\) | lower bound \(g_0\) on \(X\) |
|---|---:|---:|---:|---:|---:|
| \([.05,.49]\) | 18 | 4 | 4 | 8 | 1 |
| \([.49,.7]\) | 75 | 11 | 10 | 25 | .49 |
| \([.7,.8]\) | 205 | 22 | 17 | 50 | .7 |

Also \(\Pr(Z>d/3)\le n^{-7/2}\). Here are details of the small interval certificate [large.cpp](large.cpp). It uses the above geometric and Bernoulli laws:
\[
 \begin{split}
 \mathbb EZ&=\sum k u_k,\qquad {\rm Var}Z=\sum k^2u_k(1+u_k),\qquad
 \mathbb E i=\sum r_k u_k,\\
 c&=\sum (pk-r_k)u_k,\quad pk-r_k=\frac{k(k-1)p^2}{q+kp},\\
 {\rm Var}(pZ-i)&=\sum \left((pk-r_k)^2u_k(1+u_k)+r_k(1-r_k)u_k\right).
 \end{split}
\]
For \(R=1+.47(1-q)^2\), the exponential moment is \(\mathbb E R^Z=\prod(1-v_k)/(1-v_kR^k)\). The certificate uses intervals of width \(1/10000\) in \(q\), summing or multiplying through \(k=512\). Since \(qR\le.82,\ R\le1.47\), \(v_k R^k\le2(k+1)(.82)^{k-1}\). Each omitted moment or log-product tail is less than \(10^{-25}\) by geometric summation (bound the summand by \(20(k+1)^3(.82)^{k-1}\)). The program allows \(10^{-8}\) for moments including the square of the mean and a factor 1.00002 on the moment generating function. For each interval with left endpoint \(q_0\) it verifies, at \(e=\lfloor8000q_0/3\rfloor\), both \(8000^{7/2}\mathbb E R^Z<R^e\) and \(e(1-1/R)>7/2\). Hence \(n^{7/2}R^{-nq/3}\) decreases for \(n\ge8000\), proving the stated tail bound by Markov's inequality.

### Transferring the moments

On the support of (1) write
\[
 u(Z,i)=\frac{\binom{n-Z}{j-i}}{\binom n j\,p^i q^m}
       =\frac{\Pr(\operatorname{Bin}(n-Z,p)=j-i)}
                    {\Pr(\operatorname{Bin}(n,p)=j)} .
\]
Elsewhere put \(u=0\). The normalizer of the reweighting is \(\mathcal E=\mathbb E u=E(n,j)/(\binom n j H)\). The ordinary Stirling inequalities with log error in \([0,1/(12k)]\) give \(u\le1.4\sqrt n\) everywhere. On the bulk \(Z\le d/3\), \(j-i\ge j/3,\ d-m\ge 2d/3\). All such terms belong to (1). With \(p'=(j-i)/(n-Z)\),
\[
 u=\left(\frac{(n-Z)j d}{n(j-i)(d-m)}\right)^{1/2}
           \exp(-(n-Z)D(p'\Vert p)+\epsilon),\qquad
           |\epsilon|\le .002 ,
\]
where \(D\) is binary relative entropy. The error follows by adding the six reciprocal Stirling bounds, using \(n\ge8000,\ d\ge400,\ j\ge1600\). Hence \(u\le 2.14\). Also \(D(p'\Vert p)\le(p'-p)^2/(pq)\) from \(\log x\le x-1\). The prefactor is at least \(1-Z/n\), so on the bulk
\[
              u\ge1-.002-Z/n-\frac{(pZ-i)^2}{(n-Z)pq}.
\]
The table gives \(\mathbb E(pZ-i)^2/(pq)\le2150\) in every band. As \(n-Z\ge.73n\), the argument obtains
\[
     \mathcal E\ge1-.002-n^{-7/2}-205/n-2150/(.73n)>.60 .
\]

On the bulk the prefactor in (4) is at most \(2.06/q\). Put \(q_0\) equal to the lower endpoint of the band. By the triangle inequality in \(L^2\), the expectation under the unrestricted law of the square in (4) is at most
\[
                          B_2=(\sqrt V+z(1+C/q_0)/8000)^2 .
\]
On the complementary tail use \(X\le d+1,\ 1/X\le 1/.49,\ B\le1.05\), so \(n(d+1)(X-B)^2/X\le1.01n^3\). Multiplying by the tail probability, \(1.4\sqrt n\) and \(1/.60\) gives a contribution below 3. This proves
\[
 n(d+1)\mathbb E_*[(X-B)^2/X]\le (2.14/.60)(2.06/q_0)B_2+3,
 \qquad
 \mathbb E_* i\le (2.14/.60)I+1 .
\]
Finally \(m=d+1\) in the extra terms for \(n+1\), so they all lie in the tail. Their binomials are 1 and \(p^i q^m\ge p^j q^{d+1}\). The same binomial mass bound gives \(n(d+1)\nu\le n(d+1)\,1.4\sqrt n\, n^{-7/2}/(.60q)<1\).

Substitute these bounds in (3), with \(\mathbb E_*[1/X]\le1/g_0,\ \mathbb E_*X\ge g_0\). At \(n=8000\), rounding the term \(.66\sqrt n\) up to 60, the resulting upper bounds on the left are \(1396,895,959\), respectively. The right sides are at least \(3984,1156,1064\) using \(j\ge.5n,.3n,.2n\) in the three bands. The right bound grows linearly and faster than the remaining square-root term for all larger \(n\). This proves the claim.

### Verification and scope

~~~sh
c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib large.cpp -lmpfr -lgmp -o /tmp/bc_large
/tmp/bc_large
~~~

Compare [large.log](large.log). The elementary interval operators and their rounding conditions are given in [interval.hpp](interval.hpp) and [cycles.md](cycles.md).

## A uniform one-cycle estimate

This note and [cycles.cpp](cycles.cpp) give the one-cycle estimates used in the Fourier argument. The only parameter cutoff here is \(0<t\le0.30\). The length \(r\ge1\) is any integer, with **no** upper bound.

Put \(g(x)=x/(e^x-1)\), \(x_k(t)=k/(e^{kt}-1)\),
\(p_r(t)=\sum_{k\ge1}x_k(t)^r\), and
\[
 G=\frac{x_1(t(1-iu))}{x_1(t)},\qquad
 \frac{p_r(t(1-iu))}{p_r(t)}=G^r\Psi_r(u),\qquad d=rt/2.
\]
Write \(D=(\arg\Psi_r)'(0)\), using continuous argument near zero, and \(w_1=t/(1-e^{-t})\). The argument will use the following bounds.
\[
 \begin{split}
 &0\le D\le1.01,\qquad r w_1+D\ge r+.99,\\
 &-.005\le -2\log|\Psi_r(u)|/u^2\le1.02,\qquad
       -2\log|\Psi_r(u)|/u^2\ge .919\quad (d\le1/2),\\
 &-.005\le \arg\Psi_r(u)/u\le1.01,\qquad
        |\arg\Psi_r(u)-Du|\le .39|u|^3 .
 \end{split}                                                     \tag{C}
\]
The last two lines apply for \(0<|u|\le1/4\). For \(1/4\le |u|\le3/8\) the arguments also have \(-2\log|\Psi_r(u)|/u^2\ge-.10\). All constants written as finite decimals denote exact rationals. Since \(D\) is \(r\) times the average of \(kt/(1-e^{-kt})-w_1\) with weights \(x_k^r\), nonnegativity follows from monotonicity. Also \(w_1\ge1+t/2\), so for the lower bound on the mean it suffices to show \(D+d\ge.99\).

### Analytic control and the two ends of the parameter range

Define
\[
 F(z)=g(2z/r)^r=e^{-z}\prod_{m\ge1}\left(1+\frac{z^2}{r^2\pi^2m^2}\right)^{-r},
 \qquad \psi(z)=\sum_{k\ge1} F(kz)/F(z).
\]
The product follows from Euler's product for the sine. Thus \(\Psi_r(u)=\psi(d(1-iu))/\psi(d)\). When \(|\arg z|\le\pi/4\), \(\Re z>0\), every product factor in the ratio has modulus at most one. Hence \(|F(kz)/F(z)|\le e^{-(k-1)\Re z}\). For real \(d>0\), the logarithmic derivative of \(g(x)\) belongs to \([-1,-1/2]\), so \(F(kd)/F(d)\ge e^{-2d(k-1)}\). On \(|v|\le.70\), \(z=d(1+v)\) is in this sector and
\[
               |\psi(d(1+v))/\psi(d)| \le
          \frac{1-e^{-2d}}{1-e^{-.30d}}\le 20/3 .                 \tag{C1}
\]
All Taylor estimates below are for functions real on the real axis, so along \(v=-iu\) their even terms are real and their odd terms imaginary.

For \(d\ge20\) and \(|v|\le.5\), \(|\psi(d(1+v))-1|\le(e^{10}-1)^{-1}\). Thus the logarithm about 1 has modulus below .000046. By Cauchy's estimate the absolute value of each coefficient of degree \(i\) is at most \(.000046\cdot2^i\). Summing separately from degrees 1, 2 and 3 gives all the estimates (C) and the extra modulus bound. For example the damping in absolute value is at most \(8\cdot.000046/(1-4u^2)\), below .001 even at \(3/8\).

For \(d\le1/64\), put \(I_r=\int_0^\infty F(x)\,dx\), which lies in \([1/2,1]\). For \(z=d(1+v), |v|\le.70\), rotating the integration ray does not change this integral by analyticity and exponential decay. With \(L=\log F\), the product gives
\[
 |L'(z)|\le1+|z|/3,\quad |L''(z)|\le1/3,\quad |L(z)+z|\le|z|^2/6.
\]
For the second bound use \(|a-z^2|\le|a+z^2|\) for \(a>0\). Along the ray of angle \(\phi=\arg z\), the integral of \(|F''|\) with respect to arc length is at most
\((4/3)\sec\phi+(2/3)\sec^2\phi+(2/9)\sec^3\phi<4\).
The composite trapezoidal rule with its integral error kernel bounded by \(|z|^2/8\) therefore gives
\[
     \left| z\sum_{k\ge1} F(kz)-I_r+z/2\right|\le |z|^2/2 .
\]
Using \(|z|\le1.7/64\) and \(|\log(1+w)-w|\le |w|^2/(2(1-|w|))\) consequently gives
\[
 \log\!\left(\frac{z\psi(z)}{I_r}\right)
   =(1-1/(2I_r))z+\epsilon(z),\qquad
 |\epsilon(z)|\le 2|z|^2<.00142 .
\]
The logarithm of \(\Psi_r\) is thus \(-\log(1-iu)-i(1-1/(2I_r))du\) plus the difference of the errors. The degree \(i\) coefficient of the error in \(v\) is bounded by \(.00142/.70^i\). For example for \(|u|\le1/4\) the error in the damping is at most \(2(.00142)/(.70^2-u^2)<.007\), and that in the cubic argument coefficient is at most \(.00142/(.70(.70^2-u^2))<.005\). The main terms have damping \(\log(1+u^2)/u^2\) and phase \(\arctan u-(1-1/(2I_r))du\). This proves (C) and the extra bound at this end as well.

### Finite interval certificate for the middle

The program covers \(1/64\le d\le20\). Centers \(d_0\) begin at \(1/64\) and increase by a factor \(17/16\) with endpoints rounded to binary64. Each covers \(d=d_0(1+\delta)\), \(|\delta|\le1/32\). Overlap and final coverage are checked. For \(1\le r\le159\) the loop may stop as soon as the left edge exceeds \(.151r\), since \(d\le.15r\). The interval \(0\le\lambda=1/r\le1/160\) covers **all** remaining lengths simultaneously, using the limit at \(\lambda=0\).

The computed array is the degree-22 Taylor polynomial of \(\psi(d_0(1+x))\). Terms through \(k=K=\lfloor80/d_0\rfloor+1\) are included. The code only needs the checked inequalities \(79.99<Kd_0<102.1\), accommodating rounding. By (C1) before normalization, on \(|x|\le.70\) the omitted sum is at most \(4\cdot10^{-11}B\), where \(B=(1-e^{-.299d_0})^{-1}\). Cauchy's inequality encloses its contribution to each coefficient.

* At integer \(r\) compute the constant term of each summand by exponentials and integer powers. With \(h=2d_0/r\), use the identity
\[
 \frac{d}{dx}\log(e^{h(1+x)}-1)
   =\frac{h}{1-e^{-h}}\,
       \frac{1-e^{-h}}{1-e^{-h}e^{-hx}} .
\]
The second factor on the right has coefficients \(c_0=1,\ c_j=\frac{e^{-h}}{1-e^{-h}}\sum_{i=1}^j(-h)^i c_{j-i}/i!\). Subtracting the derivative for \(kh\) from that for \(h\) and multiplying by \(r\) gives the logarithmic derivative of the summand.
* On the \(\lambda\) interval use the logarithm of the product above, with \(z=d_0(1+x)\), namely
\[
 -(k-1)z+\sum_{m=1}^{16}
 \frac{(-1)^m\zeta(2m)}{m\pi^{2m}}(k^{2m}-1)\lambda^{2m-1}z^{2m}
 +\text{remainder}.
\]
On \(|x|\le.70\), \((102.1\cdot1.70/(160\pi))^2<.12\). The omitted terms have total modulus below \(320\cdot.12^{17}/(17(1-.12))<10^{-12}\), since each increases with \(\lambda\) in absolute majorant. Cauchy's inequality again applies. The implementation uses directed MPFR zeta values.
* In both branches a logarithmic derivative \(\sum_{i\ge1}L_i x^{i-1}\) and constant \(a_0\) recover the summand coefficients by \(a_j=\sum_{i=1}^jL_i a_{j-i}/j\).

Recenter by \(x=\delta+(1+\delta)v\). For \(|v|\le.1\) one has \(|x|/.70<.2\). The omitted terms after degree 22 in \(x\) thus have sum below \(2\cdot10^{-16}B\), so recentered coefficient \(j\) gets error at most \(2\cdot10^{-16}B\,10^j\). Divide the recentered coefficients by the constant term. Let \(c_i\) now denote these **normalized** coefficients, through degree 12.

For \(w=u^2\), write \(\Psi=1-wX+iu(D-wY)\) with \(D=-c_1,\ X=c_2-wc_4+\cdots,\ Y=-c_3+wc_5-\cdots\). By (C1) the remaining error in \(Y\) is at most
\[
                 6.68 w^5 /(.699^{13}(1-.375/.699))
\]
and the error in \(X\) is at most .375 times this. For \(P=1-wX,\ F_0=(D-wY)/P,\ K_0=2X-wX^2-(D-wY)^2\) one has \(|\Psi|^2=1-wK_0\). The program checks \(P>0\) and bounds
\[
 \frac{-2\log|\Psi|}{w}= K_0\sum_{j\ge0}\frac{(wK_0)^j}{j+1},\qquad
 \frac{\arg\Psi-Du}{u^3}=\frac{DX-Y}{P}
       -F_0^3\sum_{j\ge0}\frac{(-w F_0^2)^j}{2j+3}.
\]
It uses the first three terms and geometric bounds on both tails with arguments of absolute value at most .2. On \(1/4\le |u|\le3/8\) it only needs \(K_0\ge-.10\), since \(-\log(1-x)\ge x\). Subdivision halves closed intervals and requires both children to pass.

### Arithmetic and reproduction

[interval.hpp](interval.hpp) uses binary64 elementary operations and square root with strict round-to-nearest. Each outward bias \(2^{-50}|x|+2^{-990}\) on a rounded result \(x\) exceeds the error of the preceding operation and rounding of the bias and endpoint, including subnormal cases. The program checks the mode, gradual underflow and finite endpoints. Exponential and zeta evaluations use MPFR directed bounds at both conversion and evaluation. Small spare margins separate certificate thresholds from printed rational constants.

From this directory on a machine with MPFR and GMP installed, for example on the host used here,

~~~sh
c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib cycles.cpp -lmpfr -lgmp -o /tmp/bc_cycles
/tmp/bc_cycles
~~~

Compare [cycles.log](cycles.log). A successful run must include the first line for \(r=0\), which is the common reciprocal-length interval, and the final one for \(r=159\).

## A uniform Fourier bound for the middle range

This is the principal new step for [Conjectures 4 and 5 of Ballantine, Beck and Merca](https://arxiv.org/abs/2408.13346). Let \(E(n,j)=\sum_{\lambda\vdash n}e_j(\lambda)\). The argument proves
\[
  \frac{E(n-1,j)E(n+1,j)}{E(n,j)^2}
       <\frac{(n-1)p(n-1)(n+1)p(n+1)}{n^2p(n)^2}                 \tag{1}
\]
for **all** \(n\ge8000,\ 16\le j\le n/5\). No asymptotic threshold in \(j\) is implicit. The proof uses two interval computations on compact sets, [cycles.cpp](cycles.cpp) and [margin.cpp](margin.cpp). The argument for the first is in [cycles.md](cycles.md). The second only compares explicit real functions of two variables.

### Generating functions and the target curvature

Put \(A=\pi^2/6\), \(P(t)=\prod_{k\ge1}(1-e^{-kt})^{-1}\), \(x_k=k/(e^{kt}-1)\) and \(p_r(t)=\sum_k x_k^r\) (the subscript distinguishes this power sum from the partition number). For \(t>0\),
\[
 \sum_n E(n,j)e^{-nt}=P(t)h_j(t),\qquad h_j=[y^j]\prod_k(1-yx_k)^{-1}.
\]
Indeed each occurrence of a part \(k\) has weight \(1+ky\), so the bivariate product is \(\prod_k(1-(1+ky)e^{-kt})^{-1}\). Define an integer-valued variable \(N\) proportional in law to the summands in the first display of this paragraph. Choose \(t\) by \(\mathbb E N=n\). The mean decreases strictly with derivative \(-\operatorname{Var}N\), tends to infinity at zero and to \(j<n\) at infinity.

Let \(f(\theta)=\mathbb E e^{i\theta(N-n)}\). Fourier inversion gives
\[
 2-\frac{\Pr(N=n-1)+\Pr(N=n+1)}{\Pr(N=n)}
       =\frac{\int_0^\pi 4\sin^2(\theta/2)\Re f(\theta)d\theta}
                   {\int_0^\pi\Re f(\theta)d\theta}.
\]
The denominator is positive. If this ratio exceeds \(2(1-\sqrt{Q})\), where \(Q\) is the right side of (1), the arithmetic-geometric mean inequality gives (1) since the exponential tilts cancel in the product.

The argument uses the following upper bound on the target:
\[
                 2(1-\sqrt Q)\le n^{-3/2}(\sqrt A/2+2/n)
                      \qquad(n\ge8000).                          \tag{2}
\]
Here are details. In Rademacher's convergent series for \(p(k)\) (Andrews, *The Theory of Partitions*, Theorem 5.1), set \(C=2\sqrt A,\ x=k-1/24\). The leading positive exponential is
\[
     p_0(k)=\frac{C e^{C\sqrt x}}{4\pi\sqrt2 x}
                   (1-1/(C\sqrt x)).
\]
The remaining terms with index \(m\ge2\) in the series have total absolute value at most
\(C^3\cosh(C\sqrt x/2)\sum_{m\ge2}m^{-3/2}/(6\pi\sqrt2)\), using \(|A_m(k)|\le m\) for the exponential sum and \(z\cosh z-\sinh z\le z^3\cosh z/3\) for \(z\ge0\). Including the decaying exponential at \(m=1\) gives \(|p(k)-p_0(k)|\le3 e^{C\sqrt x/2}\). In particular \(|\log p(k)-\log p_0(k)|<10^{-20} k^{-5/2}\) for \(k\ge7999\), by the bound at 7999 and monotonicity of \(k^{7/2}e^{-C\sqrt x/2}\). The negative second derivative of \(\log(k p_0(k))\) is bounded above by
\[
  \frac C{4x^{3/2}}+\frac1{2x^2(C\sqrt x-1)}
              +\frac C{4x^{3/2}(C\sqrt x-1)^2}.
\]
The term from \(\log(k/x)\) was nonpositive. For \(n-1\le k\le n+1\) this is at most \((C/4+1.5/n)n^{-3/2}\), using \(x\ge n-25/24\). Integrating with the unit triangular kernel and using \(2(1-e^{a/2})\le-a\) with \(a=\log Q\) proves (2).

### Condition on permutation cycle counts

Expand \(h_j=[y^j]\exp(\sum_{r\ge1}p_r y^r/r)\). On integer vectors \(c_r\ge0\) with \(\sum r c_r=j\) use probabilities proportional to \(\prod_r(p_r/r)^{c_r}/c_r!\). This is the permutation cycle representation. It gives the conditional form of the centered characteristic function,
\[
 f(\theta)=\mathbb E_c F_c,\qquad
 F_c=e^{-in\theta}\frac{P(t-i\theta)}{P(t)}G^j\prod_r\Psi_r(\theta/t)^{c_r},       \tag{3}
\]
where \(G=x_1(t-i\theta)/x_1(t)\) and \(G^r\Psi_r=p_r(t-i\theta)/p_r(t)\). This conditioning keeps the formula useful even when many marks occupy the same small part.

Let \(L=\sum c_r,\ b=tj,\ l=t\mathbb E L\). Then \(0\le l\le b\). For any integer \(R\ge2\),
\[
 l\le b/R+\sum_{1\le r<R}\frac{1-r/R}{r}B_r,\qquad
 B_1=A e^{.54t},\quad B_r=2/r+t\ \ (r>1),                         \tag{4}
\]
when \(t\le.30\). Indeed \(\mathbb E c_r=p_r h_{j-r}/(r h_j)\le p_r/(r x_1^r)\), by adding \(r\) copies of 1 in the complete homogeneous polynomial. For \(r>1\), \(x_k/x_1\le e^{-(k-1)t/2}\) gives the bound by a geometric series. For \(r=1\), integrate the decreasing \(g(u)=u/(e^u-1)\) to obtain \(t\sum g(kt)\le A\), and use \(1/g(t)\le e^{t/2+t^2/24}\le e^{.54t}\) by the product for the hyperbolic sine. Finally \(L\le j/R+\sum_{r<R}(1-r/R)c_r\).

The sequence \(h_m\) is log-concave in \(m\). It is a convolution of geometric sequences, followed by a coefficientwise limit. For completeness, a nonnegative sequence without internal zeros is log-concave exactly when its triangular Toeplitz matrix has nonnegative order-two minors. Products preserve this by Cauchy–Binet. The factorial moments of the cycle counts are obtained by lowering the indices in the sum, e.g.
\[
 \mathbb E c_r(c_r-1)=(p_r/r)^2 h_{j-2r}/h_j,\quad
 \mathbb E c_r c_s=(p_r/r)(p_s/s)h_{j-r-s}/h_j\quad(r\ne s),
\]
with negative indices interpreted as zero. Consequently \(\operatorname{Var}(c_r)\le\mathbb E c_r\) and different counts have nonpositive covariance. In particular for \(-a\le d_r\le a'\) with \(a,a'\ge0\),
\[
      {\rm SD}\left(\sum c_r d_r\right)\le(a+a')\sqrt{\mathbb E L}.       \tag{5}
\]
Split the coefficients into positive and negative parts and use the triangle inequality for centered variables.

### Mean and the scale of the saddle

For clarity, the standard Dedekind eta transformation used below is
\[
 P(z)=\sqrt{z/(2\pi)}\exp(A/z-z/24)\, P(4\pi^2/z),\qquad\Re z>0 .
\]
It gives \(A-.51t\le -t^2(\log P)'(t)\le A\) for \(0<t\le.30\). For the lower bound the extra negative contribution is \(4\pi^2\sum k/(e^{4\pi^2 k/t}-1)<.01t\), and the upper bound follows by the same decreasing integral as above. The mean obtained by differentiating (3), together with (C) in [cycles.md](cycles.md), gives
\[
 A-.51t+b+.99l\ \le\ t^2\mathbb E N\ \le A+1.16 b+1.04l           \tag{6}
\]
for \(t\le.30\), since \(w_1=t/(1-e^{-t})\le1.16\). At \(t=.30\), using (4) with \(R=5\) gives \(l\le b/5+3\), so the upper mean is at most \(54+4.56j<n\) in the claimed range. The saddle therefore satisfies \(t<.30\).

Define
\[
 \begin{split}
 v&=2A+b,\quad \sigma=v+1.02l,\quad
 T=\min\{.30,b/16,\sqrt{(A+1.16b+1.04l)/8000}\},\\
 M&= A+b+.99l-.51T,\qquad h=T/\sigma,\qquad
 \rho=(\sqrt A/2+2T^2/M)\sigma/M^{3/2}.
 \end{split}                                                     \tag{7}
\]
In particular \(t\le T,\ t^2 n\ge M\). In (4) one may replace \(t\) on the right by \(T\). By (2), after scaling by \(\sigma/t^3\) it suffices to beat the target \(\rho\). Set
\[
 u=\theta/t,\quad x=\sqrt{\sigma/t}\,u,\quad
       g_0(x)=4(\sigma/t^3)\sin^2(\theta/2).
\]
The argument requires \(\int (g_0(x)-\rho)\Re f(\theta)\,dx>0\) over \(0\le\theta\le\pi\). It follows that \(0\le x^2-g_0(x)\le T^2 h x^4/12\).

### Major arc

Take \(0\le u\le1/4\). For the partition factor in (3),
\[
 -Au^2/t\le \log|P(t-i\theta)/P(t)|
       \le -Au^2/(t(1+u^2))+.251u^2 .
\]
The phase differs from its linear term by at most \((A/t+.17)u^3\). Indeed the main terms of its logarithm are \(\frac12\log(1-iu)+(A/t)((1-iu)^{-1}-1)+itu/24\). The eta correction \(\log P(4\pi^2/(t(1-iu)))\) on the complex circle \(|u|=.70\) has modulus below \(10^{-31}\), since \(\Re (1-iu)^{-1}\ge1/1.70\). Cauchy's estimate bounds the even real and odd imaginary errors separately. The same upper modulus inequality holds on \(1/4\le u\le2\) since the real correction there has modulus below \(10^{-10}\).

For the common geometric factor,
\[
 |G|^{-2}=1+\frac{\sin^2(tu/2)}{\sinh^2(t/2)},\qquad
 -u^2/2\le\log|G|\le -(1-.1t^2-u^2)u^2/2 .
\]
For \(u\le3/8\) the fraction is at least \((1-.1t^2)u^2\), using \(\sin z/z\ge1-z^2/6\) and \(\sinh z/z\le e^{z^2/6}\). Apply \(\log(1+x)\ge x-x^2/2\). The phase error after the linear term is at most \(.34u^3\) by expanding \(-\log(1-e^{-t+i\theta})\) and bounding \(t^3\sum m^2e^{-mt}\le 2\). For the latter, the sum equals \(\cosh(t/2)/(4\sinh^3(t/2))\). The inequality \(\sinh^3 y\ge y^3\cosh y\) follows by differentiating \(3\log(\sinh y/y)-\log\cosh y\), or by its power series for the difference.

Write \(F_c=\exp(B_c+iH_c)\) with phases followed from zero and let \(\bar B=\mathbb E B_c\). Define
\[
 \begin{split}
 w_0&=(v-.51T-.1T^2 b-.005 b)/\sigma,\qquad
 w=w_0+.919(l-bT)_+/\sigma,\\
 w_b&=w_0-v/(16\sigma),\qquad w_c=w-v/(16\sigma),\\
 a&=1.015^2 l/\sigma,\qquad z=h((A+.17T+.34b+.39l)/\sigma)^2,\quad
 s=.513\sqrt{lT}/\sigma .
 \end{split}                                                       \tag{8}
\]
The preceding estimates and (C) imply
\[
 \begin{split}
 -x^2/2 \le \bar B&\le -(w-(v/\sigma)u^2)x^2/2,\\
 B_c&\le -(w_0-(v/\sigma)u^2)x^2/2,\\
 {\rm SD}(B_c)&\le s x^2,\qquad \mathbb E H_c^2\le a x^2+z x^6 .
 \end{split}                                                       \tag{9}
\]
For the improved upper bound on the mean log modulus, at most \(b\) cycles can have \(rt>1\), since \(\sum r c_r=j\). For the standard deviations, use (5) with the ranges of the residual log modulus and phase. The expected linear phase vanishes exactly by the choice of \(t\), so the bound for the mean phase uses only the cubic errors. These observations avoid any Gaussian assumption for the cycle-count distribution.

Let \(U\) denote the exponential of the pointwise upper bound on \(B_c\) in (9). The exponential function on that range is \(U\)-Lipschitz. Hence
\[
 e^{\bar B}(1-\mathbb E H_c^2/2)-Usx^2
       \le\Re f(\theta)\le e^{\bar B}+Usx^2 .
\]
Use the lower inequality when \(x^2\ge\rho\) and the upper one otherwise. For the main term \((x^2-\rho)e^{\bar B}\) one can replace the exponential by \(e^{-x^2/2}\) except for a loss where \(x^2<\rho\). **On that interval use the bound with \(w_c\)**, so the loss is at most \((1-w_c)\rho^{5/2}/15\) by integrating \((\rho-x^2)x^2/2\). A sharper version used below instead keeps the small quartic contribution, giving
\[
           (1-w)\rho^{5/2}/15 + (hv/\sigma)\rho^{7/2}/35 .         \tag{10}
\]
Indeed \(e^{\bar B}-e^{-x^2/2}\le ((1-w)x^2+(hv/\sigma)x^4)/2\) by (9) and the fact that both exponents are nonpositive.

For the other losses write
\[
 \begin{split}
 C_k(W)&=\sqrt{\pi/2}(2k-1)!!\,W^{-k-1/2},\\
 D_k(W)&=C_{k+1}(W)-\rho C_k(W)
                 +2\rho^{k+3/2}/((2k+1)(2k+3)),\\
 J_k(W,W')&=D_k(W)+(hv/(2\sigma))D_{k+2}(W'),\\
 R(W,X)&= e^{-WX^2/2}(X/W+1/(XW^2)),\qquad X_0=1/(4\sqrt h).
 \end{split}                                                       \tag{11}
\]
Here \(C_k\) is the half-line Gaussian moment of degree \(2k\), and \(D_k\) bounds the same moment multiplied by \((x^2-\rho)_+\), since on the subtracted interval the exponential is at most one. For the absolute value instead, add the last term of \(D_k\) once more. In applying this observation to \(U\) below, take care to include that term in **both** moments of \(J_k\). The estimate for \(J_k\) uses
\[
 e^{-(W-(v/\sigma)u^2)x^2/2}
 \le e^{-Wx^2/2}+(hv/(2\sigma))x^4 e^{-W'x^2/2},\qquad W'=W-v/(16\sigma).
\]
Finally \(\int_X^\infty x^2 e^{-Wx^2/2}\,dx\le R(W,X)\) by integration by parts. The major arc ends at \(x\ge X_0\).

It follows that the major arc contributes at least \(\sqrt{\pi/2}(1-\rho)-L_1-\dots-L_5\), with
\[
 \begin{split}
 L_1&=(1-w)\rho^{5/2}/15+(hv/\sigma)\rho^{7/2}/35,\\
 L_2&=(a J_1(w,w_c)+z J_3(w,w_c))/2,\\
 L_3&=s\left[J_1(w_0,w_b)+2\rho^{5/2}/15+
                          (hv/(2\sigma))2\rho^{9/2}/63\right],\\
 L_4&=T^2h C_2(w_b)/12,\qquad L_5=R(1,X_0).
 \end{split}                                                       \tag{12}
\]
Here \(L_2\) accounts for phase errors, \(L_3\) for variation of log modulus, \(L_4\) for replacing \(g_0\) by \(x^2\), and \(L_5\) for completing the main Gaussian integral.

### The rest of the integral

In the remaining region \(|g_0-\rho|\le x^2\), since \(X_0>2,\ \rho<1.01\) as checked below. For \(1/4\le u\le3/8\), the partition factor is at most \(\exp(-1.35u^2/t)\). The geometric bound gives \(\log|G|\le-.46u^2\), since \(\log(1+.991u^2)/(2u^2)>.46\). The extra modulus estimate in [cycles.md](cycles.md) therefore bounds the entire mark factor in (3) by \(\exp(-.405j u^2)\), using \(L\le j\). The absolute integral on this arc is at most
\[
                        L_6=R((2.70+.81b)/\sigma,X_0).
\]

For larger \(u\) the argument uses an elementary comparison. In the average defining a single \(p_r(t-i\theta)/p_r(t)\) let \(k\) have probabilities proportional to \(x_k^r\). Then
\[
 \left|p_r(t-i\theta)/p_r(t)\right|\le \mathbb E H_k^r,\qquad
 H_k=\left(1+\sin^2(k\theta/2)/\sinh^2(kt/2)\right)^{-1/2}.
\]
Shifting the entire sum of weights by \(m\) positions shows that
\(\Pr(k>m)\le e^{-mrt/2}\). If \(H_k\le e^{-a}\) for \(kt\le q\), then with \(c=(q-.30)/2\)
\[
 \log\mathbb E H_k^r\le -ar+\log(1+e^{-cr}(e^{ar}-1))
                         \le-ar(1-e^{-(c-a)r}).
\]
For \(0\le u\le1,\ kt\le2\), the ratio \(|\sin(k\theta/2)|/\sinh(kt/2)\) is at least \(u\sin(1)/\sinh(1)\). Take \(a=.20u^2,\ c=.85\), giving a bound \(-.09r u^2\). For \(1\le u\le2,\ kt\le1.5\) the ratio is at least \(\sin(.75)/\sinh(.75)\), so \(a=.25,\ c=.60\) give \(-.07r\).

For the partition factor on the intervals \([3/8,1/2],[1/2,3/4],[3/4,1]\), the upper bounds \(-C u^2/t\) on the log modulus hold respectively with \(C=1.23,.97,.73\), by §4. On \([1,2]\) use \(-A/(2t)+(\log 5)/4+10^{-10}\le-.69/t\). Thus the next two losses are bounded by
\[
 \begin{split}
 L_7&=\sum_{(q,C)=(3/8,1.23),(1/2,.97),(3/4,.73)}
             R((2C+.18b)/\sigma,q/\sqrt h),\\
 L_8&=(8/3)h^{-3/2}\exp(-(.69+.07b)/T).
 \end{split}
\]

Finally, in \(\log P\) keep only the first term of each series \(-\log(1-e^{-kt})\) when bounding the damping, since all other terms give nonnegative damping. This gives
\[
 \log|P(t-i\theta)/P(t)|\le-\sum_{k\ge1}e^{-kt}(1-\cos k\theta)
       =-\tfrac12\coth(t/2)(1-H_1^2)\le-(1-H_1^2)/t .
\]
In each \(p_r\) keep only the \(k=1\) improvement over the trivial bound, using \(\Pr(k>1)\le e^{-rt/2}\). This yields
\[
 \log\mathbb E H_k^r\le -rt/2+\log(1+(e^{rt/2}-1)H_1^r)
           \le -rt(1-(H_1 e^{t/2})^r)/2 .
\]
If \(u\ge q\) and \(\theta\le\pi\), the ratio \(\sin(\theta/2)/\sinh(t/2)\) is at least \(\sin(.15q)/\sinh(.15)\) for \(2\le q\le10\). Consequently \(|F_c|\le\exp(-C/t-D b)\) with the following safe values.

| \(q\) | \(C\) | \(D\) |
|---:|---:|---:|
| 2 | .77 | .21 |
| 3 | .88 | .29 |
| 6 | .96 | .37 |
| 10 | .97 | .40 |

They follow by substitution into \(1-H_1^2,\ (1-H_1 e^{.15})/2\), respectively. In all four cases \(H_1e^{.15}<1\). This gives
\[
 \begin{split}
 L_9&=\sum_{(q,C,D)=(3,.77,.21),(6,.88,.29),(10,.96,.37)}
              \frac{q^3}{3h^{3/2}}\exp(-C/T-D b),\\
 L_{10}&=\frac{\pi^3}3(\sigma/T_1^3)^{3/2}\exp(-.97/T_1-.40 b),
           \qquad T_1=\min(T,.97/4.5).
 \end{split}
\]
In \(L_9\), \(q\) is the upper endpoint of each interval. For \(L_8,L_9\) replacing \(t\) by \(T\) uses that \(y^{-3/2}e^{-C/y}\) increases for \(0<y\le .30,\ C\ge.69\). In \(L_{10}\) the exponent of \(y\) is \(-9/2\), hence the indicated cap.

### Verifying the numerical inequalities for all parameters

It remains to show
\[
              \sqrt{\pi/2}(1-\rho)>L_1+\cdots+L_{10}.                \tag{13}
\]
Only \(b>0,0\le l\le b\) subject to (4) with \(t\) replaced by \(T\) occur. The formulas use just \(b,l\), without access to the actual saddle point.

**Middle.** On \(1/32\le b\le512\), [margin.cpp](margin.cpp) starts with each dyadic \(b\)-interval and \(l/b\in[0,1]\). On each rectangle it either excludes the rectangle by (4) for \(R\le20\), verifies \(w_b,w_c>.10,\ X_0>2,\ \rho\le1.01\) and strict (13) by outward interval evaluation, or splits one variable and requires both closed children. If a box cannot be certified by depth 40 the program aborts. The [run](margin.log) completed at maximum depth 17. The smaller of the two endpoints used in the displayed margin is rounded down internally. The decimal log is diagnostic. The Boolean interval comparison is the test.

**Small \(b\).** Here \(0<b\le1/32\), \(0\le l\le b\). Put \(y=b+l\), so \(T\le b/16,\ h\le .01901 b,\ M\ge A+.968y\). From (7),
\[
 \rho\le (1+1.02 y/(2A))(1+.008b^2)(1+.968y/A)^{-3/2}
 \le (1+.311y)/(1+.882y)\le1-.54 y .
\]
Hence the left side of (13) is at least \(.676(b+l)\). By (8) one has \(1-w\le.322b,\ w\ge w_0\ge.989,\ w_b,w_c\ge.926,\ a\le.314l,\ z\le.079T,\ s\le.040b\). The full moments in (11) also bound the costs of both \((x^2-\rho)_+\) and \(|x^2-\rho|\), the latter with the small added integral where \(x^2<\rho\). More explicitly, \(D_k(W)\le C_{k+1}(W)\) here, and this still holds if the last summand of \(D_k\) is doubled, since \(W\le1,\ \rho\le1,\ k\ge1\). Thus the cost factors with \(k=1,3\) in (12), including the extras for \(L_3\), are less than 3.93 and 145 respectively by
\(C_{k+1}(.989)+.00030 C_{k+3}(.926)\). Consequently
\[
 L_1<.023 b,\quad L_2<.618l+.359b,\quad L_3<.158b,\quad L_4<.001 b.
\]
Also \(L_5+\cdots+L_{10}<.001b\). For explicit bounds, in the five \(R\) terms use \(W\ge .40,\ X\ge .25/\sqrt{.01901 b}\). Their sum divided by \(b\) is bounded by the value at \(b=1/32\) of \(5R(.40,.25/\sqrt{.01901b})/b\), below \(10^{-5}\). This uses monotonicity of \(b^{-p}e^{-c/b}\) for \(b<c/p\). In \(L_8,L_9,L_{10}\) use \(\sigma\le3.36,\ T\le b/16\) with the same monotonicity, giving a combined bound below \(10^{-10}b\). These inequalities prove (13).

**Large \(b\).** For \(b\ge512\), (4) at \(R=20\) gives \(l\le b/20+4<.08b\). Thus \(\sigma\le1.09b,\ M\ge b,\ h<.00060,\ \rho<.04\), and (8) gives \(w\ge w_0\ge.89,\ w_b,w_c\ge.82,\ a<.083,\ z<.00010,\ s<.004\). Equations (11)–(12), using full moments as in the small case, give \(L_1+\cdots+L_5<.4\). For instance the two cost factors are bounded by \(C_{k+1}(.89)+.00030 C_{k+3}(.82)<5.3,247\) for \(k=1,3\), respectively. In \(L_6\) use \(W>.74,\ X>.25/\sqrt{.00060}\), and in \(L_7\) use \(W>.16,\ X>.375/\sqrt{.00060}\), for a combined bound below .001. The final three losses sum to less than .001 by using \(\sigma\le1.09b,\ T\le.30,\ T_1\le.97/4.5\) and the decreasing functions \(b^{3/2}e^{-c b}\) for \(b\ge512,\ c\ge .21\). This proves (13) also at this end. All ranges have \(X_0>2\).

### Reproduction

Run the [one-cycle certificate](cycles.md) first. Then, on the same host,

~~~sh
c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib margin.cpp -lmpfr -lgmp -o /tmp/bc_margin
/tmp/bc_margin
~~~

Compare [margin.log](margin.log). Both programs use [interval.hpp](interval.hpp) with the compilation and rounding assumptions recorded in [cycles.md](cycles.md). The recurrence of the distribution of \(N\) is used only through the analytic generating functions and moment identities. No step extrapolates an observed sign from integer samples.

## Small fixed columns by a collision majorant

This note proves (1) of [the Fourier note](fourier.md) for \(2\le j\le8,\ n\ge25600\), and for \(9\le j\le15,\ n\ge409600\). The extra range \(9\le j\le15,\ 25600\le n\le409600\) is treated at the end. The argument adapts the nonnegative deficit and log-concavity reduction of the earlier Bucharest NUMTHEORY-41 archive, giving a new coefficient majorant and a short rational calculation.

### Deficit and its second difference

Write \(P(s)=\prod(1-e^{-ks})^{-1}\), \(q=e^{-s}\), and \(\partial=-d/ds\). Set
\[
 V(n)=\frac{j!E(n,j)}{n^j p(n)},\quad U(n)=1-V(n),\quad
 S(s)=\sum_{k\ge1}\frac{k^2}{e^{ks}-1},\qquad D_j=P^{-1}\partial^{j-2}(PS).
\]
There are coefficients \(b_m\ge0\), independent of \(n\), with
\[
 U(n)=\sum_{m=1}^n b_m w_m(n),\quad w_m(n)=\frac{p(n-m)}{n^jp(n)},\qquad
 \sum b_m q^m\ \preceq\ {j\choose2}D_j.                         \tag{1}
\]
Here \(p(k)=0\) for \(k<0\), and \(\preceq\) is coefficientwise order. To prove this, label individual occurrences in a partition \(\lambda\). The polynomial \(|\lambda|^j-j!e_j(\lambda)\) counts the weighted ordered selections of \(j\) occurrences with a collision. A choice has weight the product of its parts. Counting a specified colliding pair and summing over pairs overcounts each such choice. The majorant polynomial is \(\binom j2|\lambda|^{j-2}\sum_i\lambda_i^2\).

Division of the corresponding generating series by \(P\) preserves the two nonnegativities in this particular comparison. Indeed group selections by their exact equality pattern on occurrence indices. For an assignment of part sizes to its blocks let \(s_k\) be the number of blocks using part size \(k\). Then the ordered choices give a falling factorial in the multiplicity \(a\) of each \(k\). Their series after removing its partition factor is
\((1-q^k)\sum_{a\ge0}(a)_{s_k}q^{ka}=s_k!q^{ks_k}/(1-q^k)^{s_k}\).
All coefficients are nonnegative, including when a pattern is weighted by its number of colliding pairs minus one. The series for \(\sum_i\lambda_i^2\) is \(PS\), and multiplication by \(|\lambda|\) amounts to \(\partial\). This proves (1).

Use the centered second difference \(\Delta^2\), and let \(L=\log(n^2/(n^2-1))\), \(\epsilon_m=\Delta^2\log p(n)-\Delta^2\log p(n-m)\) for \(m<n\). The desired inequality is equivalent to \(\Delta^2\log V(n)<(j-1)L\). Since \(V>0\) on the three arguments and \(\Delta^2\log V\le-\Delta^2U/V\), a sufficient condition is
\[
 n^2\left(\sum_{1\le m<n} b_m w_m(n)(\epsilon_m)_+
                   +3 b_n w_n(n)\right)<j-1.                   \tag{2}
\]
Indeed \(\Delta^2 w_m(n)\ge w_m(n)\Delta^2\log w_m(n)=w_m(n)(jL-\epsilon_m)\) when \(m<n\), by \(e^x\ge1+x\). For \(m=n\) use \(\Delta^2 w_n(n)\ge-2w_n(n)\), and for \(m>n\) the second difference is nonnegative. Now \(jL<1,\ L\ge1/n^2\), so (2) gives \(-\Delta^2U<(j-1)L-jLU\le(j-1)LV\).

### A two-range estimate

Retain \(A=\pi^2/6,\ c=\sqrt A,\ C=2c\) and \(p_0\) from §1 of [fourier.md](fourier.md). For \(1\le m\le n/2-2\), the log remainder given there implies
\[
 \frac{p(n-m)}{p(n)}\le1.001 e^{-(c/\sqrt n-1.01/n)m},\qquad
 (\epsilon_m)_+\le m n^{-5/2}\exp(3.5(m+2)/n).
\]
Here are details of the differences. With \(x=k-1/24\), \(g=\log p_0(k)\), one has \(g'\ge c/\sqrt x-1/x\ge c/\sqrt n-1.01/n\) on the required segment because the lower function decreases. Also
\[
 g'''(k)=\frac{3C}{8x^{5/2}}-\frac2{x^3}
       +\frac1{x^3}\sum_{a\ge1}\frac{(a+2)(a+4)}8(C\sqrt x)^{-a}
          \le .963 x^{-5/2}
\]
since \(x>12798\) and the series is less than .01. Integrate \(g'''\) over a segment of length \(m\) against the unit triangular kernel for the centered difference. Throughout, \(x/n\ge1-(m+25/24)/n\), and \(-\log(1-v)\le2v\log2\) for \(0\le v\le1/2\). The total error of the two second differences is at most \(8\cdot10^{-20}(n/2)^{-5/2}\). These give the asserted bounds. Thus, with \(s=c/\sqrt n-4.6/n\), the contribution of this range to (2) is at most
\[
              \binom j2\frac{1.01\,\partial D_j(s)}{n^{j+1/2}}.   \tag{3}
\]

On the remaining range \((\epsilon_m)_+\le 2\log2<3\) for \(m<n\), since \(p(k)\le p(k+1)\le2p(k)\). To see the upper inequality, for partitions with a one remove it, and on the complementary class decrease a smallest part by one to get a unique minimum. Also \(p(k)\le e^{2c\sqrt k}\) by \(\log P(s)\le A/s\) (expand the logarithm and use \(e^x-1\ge x\)) with \(s=c/\sqrt k\), including \(k=0\) by inspection. Conversely \(p(n)\ge e^{2c\sqrt n}/(10n)\) by the displayed Rademacher remainder in the Fourier note. By concavity of the square root,
\[
                 \frac{p(n-m)}{p(n)}\le10n e^{-cm/\sqrt n}.
\]
Putting \(s'=c/(2\sqrt n)\), \(m>n/2-2\), and using \(30 e^{c/\sqrt n}<31\), the balance of (2) is at most
\[
              \binom j2\frac{31 n^3}{n^j}e^{-c\sqrt n/4}D_j(s').  \tag{4}
\]

### Checking only fourteen rational endpoints

Use the positive polynomials
\[
 f_i=\partial^i\log P\ (i\ge1),\quad S_i=\partial^i S,\quad M_a=P^{-1}\partial^aP,\qquad
 M_0=1,\quad M_{a+1}=\sum_{i=0}^a\binom ai f_{i+1}M_{a-i},\quad
 D_j=\sum_{i=0}^{j-2}\binom{j-2}i S_i M_{j-2-i}.
\]
Use the product rule for their derivatives, shifting \(f_i,S_i\) to \(f_{i+1},S_{i+1}\) respectively. For any \(s>0\),
\[
 f_i(s)\le A\left(\frac{i+1}2\right)^2
                  \left(\frac{i+1}{e}\right)^{i-1}s^{-i-1},\qquad
 S_i(s)\le2.405\left(\frac{i+3}3\right)^3
                  \left(\frac{i+3}{e}\right)^i s^{-i-3}.            \tag{5}
\]
In fact \(f_1\le A/s^2\) by the decreasing integral, and \(S_0\le2\zeta(3)/s^3\) by summing \(\sum k^2e^{-rk s}\le2/(rs)^3\) as in §3 of the Fourier note. To get the first bound of (5), in the sum for \(f_1\) at \(2s/(i+1)\) bound the extra multiplier \((kr)^{i-1}e^{-(i-1)skr/(i+1)}\) by its supremum. For the second do the same with \(S_0\) at \(3s/(i+3)\). The elementary zeta bound uses the first 20 terms plus the integral tail.

In the resulting bound for \(M_a\), powers \(s^{-d}\) have \(d\le2a\), so \(D_j\) has \(d\le2j-1\) and \(\partial D_j\) has \(d\le2j\). Consequently (3) after substitution is a sum of decreasing terms proportional to \(n^{(d-2j-1)/2}(c-4.6/\sqrt n)^{-d}\). In (4) they are proportional to \(n^{3+d/2-j}e^{-c\sqrt n/4}\), decreasing since \(3+d/2-j\le5/2\) and \(\sqrt n\ge160\).

[deficit.py](deficit.py) checks (3) plus (4) is strictly below \(j-1\) at the indicated lower endpoint for each \(j\). It uses **rational arithmetic** with \(A<1.645,\ c>1.2825,\ e>2.718\), lowering the positive exponent \(c\sqrt n/4\) to an integer in the exponential denominator. Run `python3 -I deficit.py` and compare [deficit.log](deficit.log). The maximum certified upper bound divided by \(j-1\) is below .76.

### Joining the ranges

For \(9\le j\le15,\ 25600\le n\le409600\), apply the proof in [fourier.md](fourier.md) with
\[
 T=\min\{.30,b/9,\sqrt{(A+1.16b+1.04l)/25600}\}.
\]
The only use of the two original lower thresholds before the numerical check is to bound \(t\) by \(T\) and to ensure the curvature and saddle estimates, which remain valid here. By (6) of that note, \(nt^2\ge A\) and \(nt^2\le A+2.20b\). Thus \(b=jt\ge9\sqrt{A/409600}>1/64\). Also \(25600 b^2\le225(A+2.20b)\), giving \(b<1/4\). The additional call in [margin.cpp](margin.cpp) checks the entire rectangle \(1/64\le b\le1/4,\ 0\le l/b\le1\) with this \(T\). See the final line of [margin.log](margin.log). This proves the claimed intermediate range.

## References and supporting material

Cristina Ballantine, George Beck, Mircea Merca, *Partitions and elementary symmetric polynomials -- an experimental approach* (2024), [arXiv:2408.13346](https://arxiv.org/abs/2408.13346).

[Problem statement](../problem.md) · [Earlier material](../proof.md)

[columns.c](columns.c) · [columns.log](columns.log) · [cycles.cpp](cycles.cpp) · [cycles.log](cycles.log) · [cycles.md](cycles.md) · [deficit.log](deficit.log) · [deficit.md](deficit.md) · [deficit.py](deficit.py) · [finite.c](finite.c) · [finite.log](finite.log) · [fourier.md](fourier.md) · [interval.hpp](interval.hpp) · [large.cpp](large.cpp) · [large.log](large.log) · [large.md](large.md) · [margin.cpp](margin.cpp) · [margin.log](margin.log)
