---
title: "No Two-Run Cycles in the Subprime Fibonacci Recurrence"
author: "Pomirleanu Vlad-Andrei"
date: "2 December 2026"
geometry: margin=1in
---

## Abstract

Guy, Khovanova and Salazar asked whether a nonconstant positive subprime Fibonacci cycle could have exactly two even terms (Conjecture 13). We rule out such cycles of every period. A determinant equation for two consecutive runs bounds the odd divisors apart from two explicit infinite formal families. In each family the proposed composite step divides a prime by itself, which the recurrence forbids. A standalone integer-only program then checks the residual finite cases. This result is independent of the question of eventual cycling from every positive seed.

## 1. Run decomposition

For a positive integer \(n\ge2\), let \(d(n)=1\) if \(n\) is prime and otherwise its least prime factor. The recurrence sends \((a,b)\) to \((b,(a+b)/d(a+b))\). In a periodic orbit the gcd of consecutive terms is constant, since the next gcd divides the previous gcd. If it is larger than one, every sum is composite and every new term is at most the maximum of its two predecessors. Equality with the cycle maximum then forces both predecessors to equal that maximum; induction backwards makes the cycle constant. The same maximum argument excludes a cycle whose steps all divide. The pair \((1,1)\), the only source of the prime even sum 2, reaches a period-18 cycle with four even terms; the verifier computes this directly.

In a nonconstant cycle with two even terms, start at a checkpoint \((a,b)\) just after one even term \(b\), with \(a\) odd. The next two terms are odd because their sums are odd and their divisors (including the label 1) are odd. Afterward adjacent odd terms are averaged until the first even term. This gives a word \((p,q,2^h;r,s,2^k)\), where the notation \(2^h\) in the word means \(h\) copies of the divisor 2, \(h,k\ge1\), and each of \(p,q,r,s\) is 1 or an odd prime.

Set \(V=a+2b,\ D=a-b\). A half-step keeps \(V\) fixed and multiplies \(D\) by \(-1/2\). The two odd-label steps with divisors \(p,q\) have matrix
\[
  \frac1{3pq}\begin{pmatrix}a_1&b_1\\c_1&d_1\end{pmatrix},
  \qquad (a_1,b_1,c_1,d_1)
  =(2(p+q+2),\,q+2-2p,\,2q-p-2,\,p+q-1).
\]
Use the analogous subscript 2 for \((r,s)\). Writing \(x=(-1/2)^h,\ y=(-1/2)^k\), the determinant equation for eigenvalue 1 of the two-run map is
\[
  J+Kx+Ly+Mxy=0,\qquad
  (J,K,L,M)=(9pqrs-a_1a_2,\,-b_2c_1,\,-b_1c_2,\,9-d_1d_2).
  \tag{1}
\]
Indeed the successive run matrices are obtained by left-multiplying their odd-step matrices by \(\operatorname{diag}(1,x)\) and \(\operatorname{diag}(1,y)\); the determinant of their product is \(xy/(pqrs)\). Notice that \(J,K,L\) are odd for genuine odd labels.

## 2. Exactly two prime-sum labels

No label 1 is impossible by the maximum argument. With four 1's, each odd-step pair sends \(V=a+2b\) to \(3a+5b>V\), and the half-steps leave it unchanged. With three 1's, rotate the runs to put \((1,1)\) first and let \(Q\ge3\) be the remaining prime. Equation (1) gives \(J=-7Q-48\), \(|K|+|L|\le3Q,\ |M|\le2Q\), violating \(|J|\le (|K|+|L|)/2+|M|/4\).

For just one 1, rotate to put \((1,P)\) or \((P,1)\) first, with second pair \((p,q)\); put \(u=1/P,v=1/p,w=1/q\). After dividing (1) by \(Ppq\), the coefficients \(J_0,M_0\) are
\[
 J_0=9-4(1+3u)(v+w+2vw),\qquad M_0=9uvw-v-w+vw.
\]
Write \(B=v+2vw-2w,\ C=2v-w-2vw\). The magnitudes of \(K_0,L_0\) are \((|B|(2-3u),|C|)\) or \((|B|,|C|(2-3u))\), respectively. The margin \(J_0-(|K_0|+|L_0|)/2-|M_0|/4\) is concave in each variable separately on \([0,1/3]^3\), since the quantities inside the absolute values are separately affine. Its minimum is at a vertex. The verifier evaluates all 16 cases exactly; the smallest margin is \(186/108>0\). There must therefore be precisely two labels 1.

## 3. Bound the divisors

If both 1's occur in the same run, put it first and call the other labels \(p,q\ge3\). Equation (1) has \(J=9pq-16(p+q+2)\), \(|K|+|L|\le3(p+q)\), and \(|M|=|10-p-q|\le p+q\). In particular \(9pq\le (73/4)(p+q)+32\). If one prime is at least 11, this fails already at \((p,q)=(3,11)\) and the difference only grows from that point. Thus \(p,q\in\{3,5,7\}\).

Otherwise the two primality labels are in distinct runs. Denote the odd prime divisors by \(P,Q\). Then \(J=(5P-12)Q-12(P+3)\), \(|K|+|L|\le5PQ\) and \(|M|\le PQ\). If \(P,Q\ge13\), then \(J/(PQ)\ge5-24/13-36/169>11/4\), contradicting (1). Rotate so \(P\in\{3,5,7,11\}\). For \(Q\ge48\), \(J\ge(5P-12)Q/2>0\). As \(|x|,|y|\le2^{-\min(h,k)}\), we have
\[
  2^{\min(h,k)}\le \frac{12P}{5P-12}.
\]
Fix a permissible smaller depth \(m\) and its side. The coefficients in (1) are affine in \(Q\). Substituting its eigenvalue and multiplying by \(2^m\) gives \((A Q+B)+(C Q+D)z=0\), with \(z=(-1/2)^\ell\) for the other depth. For \(A\ne0\) and \(Q\ge\max(48,\lceil2|B|/|A|\rceil)\), we obtain
\[
  2^\ell\le\left\lfloor\frac{2(|C|+|D|)}{|A|}\right\rfloor.
\]
The constant term in \(Q\) after clearing both dyadic denominators is odd: at \(Q=0\) the coefficient \(M\) is 9 and all other terms have a positive factor of 2. Hence a root in \(Q\) requires a nonzero integer leading coefficient, and then \(Q\le |B|2^\ell+|D|\). Taking the maximum over the displayed finite affine cases gives 6993 (including the thresholds for smaller \(Q\)). The verifier derives the bound itself. One attaining bound is the orientation \((1,3),(Q,1)\) with fixed \(k=3\), where \((A,B,C,D)=(21,-576,51,-81)\).

For \(A=0\) there are exactly two affine cases: \((1,3),(Q,1)\) with \(h=1\), or \((3,1),(1,Q)\) with \(k=1\). Both give \((B,C,D)=(-135,9,-9)\) and hence \(Q=15U+1\) with \(U=2^\ell\), \(\ell\ge2\) even. The formal primitive fixed pair in the first case, started before \((1,3)\), is \((6U-5,6U+4)\), and its next checkpoint is \((6U+1,9U)\). Its proposed \(Q\)-step acts on the sum \(15U+1=Q\). For the second case start before \((1,Q)\); the formal primitive fixed pair is \((5U-3,5U+2)\). The second step, labeled \(Q\), acts on \(a+2b=15U+1=Q\). These fixed pairs follow by multiplying the two run matrices above, with the longer run's diagonal \(\operatorname{diag}(1,1/U)\); the displayed pairs have gcd 1. Each formal return map has strictly positive off-diagonal entries in the original coordinates and thus at most one fixed ray. In either family, if \(Q\) is prime the sum \(Q\) is not divided. This rules out the entire unbounded part, not just small members.

## 4. Exact finite check

For fixed labels in the bounded region, let \(S=|K|+|L|+|M|\). Equation (1) forces \(2^{\min(h,k)}|J|\le S\). If \(h\) is the shorter depth, \(J2^h+(-1)^hK\) is odd and nonzero, and clearing the equation for \(y\) gives \(2^k\le2^h|L|+|M|\); the swapped bound is analogous. Thus the degree bounds for the finite check are complete, even though no cycle period was fixed in advance.

The verifier uses the original-coordinate matrices, multiplying \(\left(\begin{smallmatrix}0&d\\1&1\end{smallmatrix}\right)\) at each step and retaining the product \(D_{\mathrm{tot}}\) of denominators. If the numerator matrix is \(A\), the exact rank test is \((D_{\mathrm{tot}}-A_{00})(D_{\mathrm{tot}}-A_{11})=A_{01}A_{10}\). The primitive candidate is recovered from the ray \((A_{01},D_{\mathrm{tot}}-A_{00})\). The code checks positivity, parity, each actual divisor, and exact return. It finds **36 ordered determinant candidates, zero valid cycles**. Some formal representatives may be repeats under cyclic rotation; the count is not a classification of distinct cycles. The scan includes any small representatives of the analytically excluded towers. This completes the proof.

## References and scope

1. R. K. Guy, T. Khovanova and J. Salazar, *Conway's subprime Fibonacci sequences*, Mathematical Magazine 87 (2014), 323–337. [arXiv v2, Conjecture 13](https://arxiv.org/abs/1207.5099v2).
2. V. Ponomarenko, S. Rhinehart, L. Schwarz and J. Tong, *On Subprime Recurrences*, American Mathematical Monthly 133 (2026), 275–280. [DOI](https://doi.org/10.1080/00029890.2025.2594388). This related work studies generalized recurrences, including cycles of period two; period two is different from exactly two even terms in a cycle of arbitrary period.

This manuscript includes exact executable finite verification; it is not an end-to-end Lean formalization or an externally refereed priority claim. Conway's general eventual-cycling question is not addressed by the conclusion.

