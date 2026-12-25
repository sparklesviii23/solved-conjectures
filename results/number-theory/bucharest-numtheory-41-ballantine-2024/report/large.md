# Large numbers of selected parts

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

## 1. Very few missing parts

For \(q\le .05\), take \(c=0\). Let \(a_m=\sum_i w_{m+i,i}\). Its series is \(\prod_{k\ge2}(1-x^k-kx^{k-1})^{-1}\). At \(x=1/4\) the sum of the subtracted terms in the factors is \(31/36\), so the product of the denominators is at least \(5/36\), and \(a_m\le10\cdot4^m\).

The ratio of the binomial in (1) to \({n\choose j}\) is \((d)_m(j)_i/(n)_{m+i}\le q^m\) with falling factorials. The term of index zero alone gives the lower bound \(E(n,j)\ge {n\choose j}\). Since \(Z\le2d\), (4) is at most \(1.12\,m^3/q\) for \(m\ge1\), using \(0\le j Z/(n+1)-i\le m\) and \(d/(d+1-m)\le m\). Its expectation is below 202 by summing \(1.12\cdot40\sum_{m\ge1} m^3(.2)^{m-1}\), and \(\mathbb E_*i<4\) by the same coefficient bound. Further, \({n\choose j}={n\choose d}\ge q^{-d}\) gives \(\nu\le10\cdot4^{d+1}q^d\), hence \(n(d+1)\nu\le160d(d+1)(.2)^{d-1}\le320\). These estimates and \(X\ge1,\ j\ge.95n\) imply (3).

## 2. A comparison law for \(.05\le q\le.8\)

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

## 3. Transferring the moments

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

## Verification and scope

~~~sh
c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib large.cpp -lmpfr -lgmp -o /tmp/bc_large
/tmp/bc_large
~~~

Compare [large.log](large.log). The elementary interval operators and their rounding conditions are given in [interval.hpp](interval.hpp) and [cycles.md](cycles.md).
