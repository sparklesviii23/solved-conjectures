# Smaller arithmetic terms for primes, including full substitution

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-16-prunescu-2024/report) · Proposed proof

## Abstract

Arithmetic terms for the $n$th prime and the prime-counting function can be measured by the number of instructions or by the size of the fully expanded expression. A common binary mask yields programs with 127 and 104 instructions in the six-operation model. Substitution gives separate counts for the original five operations. The comparisons concern the specified earlier formulas and leave optimal term size and bit complexity open.

## Introduction

### The problem

Formulas for the nth prime and for counting primes can reuse a large intermediate calculation many times. Sharing these calculations reduces the two programs to 127 and 104 operations respectively. A separate count measures the cost when every repeated expression must be written out in full.

### Method

The mask is computed once in a program with shared intermediate values. In an expression tree each occurrence requires its own copy. The two counts must therefore be performed before and after substitution.

## Statement of the problem

For [Prunescu and Shunia, §1.5, Questions 3–4](https://arxiv.org/abs/2412.14594), both existential questions have affirmative answers. The count measures the size of an arithmetic term by the number of binary operations after fully substituting definitions, counting every repeated occurrence. This paper also gives the separate number of instructions if intermediate values are reused. The comparison for Question 3 is with the paper's displayed hypercube construction using its §2.1 Hamming weight formulas. Optimality and feasible bit complexity are separate questions.

The new counts for all integers \(n\ge1\) are

| Output | Shared program, six operations | Tree, six operations | Tree, original five operations |
|---|---:|---:|---:|
| \(p_n\) | 127 | 2,202 | 58,339,133 |
| \(\pi(n)\) | 104 | 1,396 | 1,666,771 |

The five operations are addition, bounded subtraction, multiplication, floor division and exponentiation. The sixth is remainder, also expressible as \(x-y\lfloor x/y\rfloor\). Constants and the input cost zero. Question 4 already follows from the packed sieve of [Shunia and Prunescu, Theorems 3.1 and 3.6](https://arxiv.org/abs/2610.13365). Their programs have 166 and 132 instructions in the same six-operation basis. Here the mask parameters are shared, its two arguments are ordered to reduce duplication upon substitution, and the rank selection uses another copy of that mask.

## A mask at common width

Fix a power of two \(E\ge2\), and \(\ell=E-1\). Put
\[
 m=2^\ell,\quad M=m+m,\quad X=M^{m+1},\quad Y=(X+1)^\ell+1,\quad
 C=1+XY,\quad V=1+Y,\quad K=X^m-2,\quad u=M-1.
\]
Use the following arithmetic expression with \(0\le x,y<E\):
\[
 J=\left\lfloor C^y V^{\ell-y}/Y^x\right\rfloor\bmod Y,\quad
 R=(J^m\bmod K)\bmod M,\qquad
 A_*(x,y)=\left\lfloor(R^E\bmod u^2)/u\right\rfloor.
\]
It returns the bitwise intersection \(d=x\mathbin{\&}y\). Indeed, let
\(f(Z)=[T^x](1+ZT)^y(1+T)^{\ell-y}\). Digit extraction gives \(J=f(X)\), since the coefficient sum at \(X\) is at most \((1+X)^\ell\). The binary digits of \(\ell-y\) complement those of \(y\). Factoring the two powers modulo two gives \(f(Z)\equiv Z^d\), by the unique binary choice for \(x\). Repeated squaring therefore gives \(f(Z)^m\equiv Z^{dm}\pmod{2m}\).

Reduce the polynomial by \(Z^m=2\). The resulting nonnegative coefficients have sum at most \(2^{\ell m+\ell}\le X/4\), using \(f(1)\le2^\ell\) and degree at most \(\ell\). Its value at \(X\) is less than \(K\), so integer reduction gives exactly that value. Since \(M\mid X\), further reduction gives \(2^d<M\). Finally \(R^E=M^d\equiv1+du\bmod u^2\), with \(1+du<u^2\). This verifies the mask for two separate bounds \(x,y<E\). Putting the more expensive operand in \(x\) uses it only once before expanding remainders.

## The formulas

Take \(t=n+1\), \(D=2^{(t+1)^2}\), \(H=2^t\), \(B=DH\). Choose \(c=nt\) for the rank program and \(c=n\) for counting. Put
\[
 k=c+1,\quad A=B^k,\quad E=A^t,\quad a=A-1,\quad b=B-1,\quad
 U=a/b,\quad G=(E-1)/b,\quad G_1=(A(cB-k)+B)/b^2.
\]
Here and below divisions of nonnegative integers mean floor division. Use the factorial term from the later paper's Appendix A.1,
\[
 g=8^{t^2},\qquad T=2^g,\qquad
 F=g^t/\big((\lfloor(T+1)^g/T^t\rfloor)\bmod T\big)=t!.
\]
Now take \(e=E^2,\ \kappa=(D+F-1)/F,\ j=H-1\), and form
\[
 \begin{split}
 R_0&=\lfloor(e+1-(a^{EF}\bmod e))/E\rfloor-FA,\\
 W&=\lfloor A_*(\kappa R_0 G_1,DjG)/D\rfloor\bmod a,\\
 \Delta&= ((A-B+1)W\bmod A)-(B^t-B^2)/b,\\
 Y_0&=HU,\qquad P=U-1-B-\lfloor A_*(\Delta+jU,Y_0)/H\rfloor .
 \end{split}
\]
These are Blocks 1–9 in Appendix B.3 of the later paper after substituting the verified mask. Its Lemmas 3.2–3.4 and Theorem 3.6 give \(c<H,\ cF<D\), and
\[
 R_0=\sum_{d=2}^n(F/d)A^d,\qquad P=\sum_{i\le c,\ i\ {\rm prime}} B^i .
\]
These sums describe values only. In particular \(\kappa R_0G_1\) has at most \(kt\) base-\(B\) fields each below \(B\), because \(G_1\) packs \(i\) at position \(i\) and \(\kappa iF/d < c(D+F)<B\). The first mask takes the integer quotient of each field by \(D\) after rescaling, giving \(\lfloor i/d\rfloor\). The reduction modulo \(a\) sums over \(d\), and the difference in \(\Delta\) counts proper divisors from 2 through \(n\). The next mask flags nonzero counts. This explains both the dependence on the packed-sieve result and why the masks have inputs below \(E\).

For counting return \(P\bmod b\). For rank put \(S=PU\bmod A\), and return
\[
                  k-\big(\lfloor A_*(S+(H-n)U,Y_0)/H\rfloor\bmod b\big).
\]
The digits of \(S\) are the prefix counts \(\pi(i)\). Each shifted digit is below \(2H<B\) and has its \(H\) bit set exactly for \(\pi(i)\ge n\). Both arguments are below \(A\). Reducing the flags modulo \(b\) counts those indices without wraparound. Since \(p_n\le n(n+1)\) by the cited Lemma 3.2, there are exactly \(k-p_n\) of them. The program thus works also for \(n=1\). If the counting domain includes zero, evaluate the counting expression at \(1+(n\mathbin{\dot-}1)\), at the cost of the corresponding extra input substitution.

## The strict size comparison

[The counting program](count.py) evaluates the above formulas on formal expressions. A node adds one operation to the sizes of its two children. In the five-operation count the remainder node instead contributes \(3+2s_x+2s_y\) for child sizes \(s_x,s_y\). The shared count increments only once per assignment operation. In particular the common mask parameters, including \(u^2\) and reusing \(\ell=E-1\), cost 14, and a call costs 13. With the original masks removed the first nine blocks cost 66 for rank and 63 for counting. The tails add eight operations and a call for rank, one operation for counting.

For a conservative lower bound on the earlier **literal term**, use its Theorem 10.1 and (12) in §2.2. Of 498 monomials in Appendix A, more than 400 visibly involve quantified variables. For instance the three pages contain at least 107, 111 and 223 signed entries containing an \(x_i\), respectively, counting only entries separated by column spaces in the text layer. Each nonfree monomial uses 42 geometric progression factors. In the literal expansion each such factor includes at least one base \(2^{2u(n)t(n)^{i-1}}v_i\), even at polynomial degree zero. The displayed nested powers and arithmetic for \(t(n)\), \(u(n)\) and this base already require at least eight operations. Thus its packed argument \(\widehat Q\) alone costs at least \(400\cdot42\cdot8\) nodes before any Hamming-weight substitution. This is already larger than the new six-operation tree.

For the original five-operation language use equations (4), (6), (7) and the shorter gcd expression (8) of the earlier paper. The fully substituted Hamming-weight tree uses its argument **530 times**. One can count ten occurrences in the central binomial formula after expanding remainder, then 53 occurrences of the binomial in the valuation with the gcd formula. The replay performs this count symbolically. Thus the literal earlier tree has at least \(400\cdot42\cdot8\cdot530=71,232,000\) operations, strictly more than 58,339,133. This compares two specified expressions. It supplies no lower bound for optimized rewritings or for primes in general.

## Verification and scope

Run
`python3 -B count.py` and `python3 -B check.py`, comparing [count.log](count.log) and [check.log](check.log). The latter uses exact masks for small word widths, then native masking and the proved reciprocal identity for small sieve examples. Evaluating the fully expanded program on large integers is impractical. Shared lengths alone did not establish the tree comparison, which required the separate argument above. A further optimization target would be reducing the maximum integer size.

## References and supporting material

Mihai Prunescu, Joseph M. Shunia, *On arithmetic terms expressing the prime-counting function and the n-th prime* (2024), [arXiv:2412.14594](https://arxiv.org/abs/2412.14594).

[Problem statement](../problem.md) · [Earlier material](../README.md)

[check.log](check.log) · [check.py](check.py) · [count.log](count.log) · [count.py](count.py)
