# A uniform one-cycle estimate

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

## Analytic control and the two ends of the parameter range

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

## Finite interval certificate for the middle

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

## Arithmetic and reproduction

[interval.hpp](interval.hpp) uses binary64 elementary operations and square root with strict round-to-nearest. Each outward bias \(2^{-50}|x|+2^{-990}\) on a rounded result \(x\) exceeds the error of the preceding operation and rounding of the bias and endpoint, including subnormal cases. The program checks the mode, gradual underflow and finite endpoints. Exponential and zeta evaluations use MPFR directed bounds at both conversion and evaluation. Small spare margins separate certificate thresholds from printed rational constants.

From this directory on a machine with MPFR and GMP installed, for example on the host used here,

~~~sh
c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib cycles.cpp -lmpfr -lgmp -o /tmp/bc_cycles
/tmp/bc_cycles
~~~

Compare [cycles.log](cycles.log). A successful run must include the first line for \(r=0\), which is the common reciprocal-length interval, and the final one for \(r=159\).
