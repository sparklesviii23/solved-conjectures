# Small fixed columns by a collision majorant

This note proves (1) of [the Fourier note](fourier.md) for \(2\le j\le8,\ n\ge25600\), and for \(9\le j\le15,\ n\ge409600\). The extra range \(9\le j\le15,\ 25600\le n\le409600\) is treated at the end. The argument adapts the nonnegative deficit and log-concavity reduction of the earlier Bucharest NUMTHEORY-41 archive, giving a new coefficient majorant and a short rational calculation.

## 1. Deficit and its second difference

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

## 2. A two-range estimate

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

## 3. Checking only fourteen rational endpoints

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

## 4. Joining the ranges

For \(9\le j\le15,\ 25600\le n\le409600\), apply the proof in [fourier.md](fourier.md) with
\[
 T=\min\{.30,b/9,\sqrt{(A+1.16b+1.04l)/25600}\}.
\]
The only use of the two original lower thresholds before the numerical check is to bound \(t\) by \(T\) and to ensure the curvature and saddle estimates, which remain valid here. By (6) of that note, \(nt^2\ge A\) and \(nt^2\le A+2.20b\). Thus \(b=jt\ge9\sqrt{A/409600}>1/64\). Also \(25600 b^2\le225(A+2.20b)\), giving \(b<1/4\). The additional call in [margin.cpp](margin.cpp) checks the entire rectangle \(1/64\le b\le1/4,\ 0\le l/b\le1\) with this \(T\). See the final line of [margin.log](margin.log). This proves the claimed intermediate range.
