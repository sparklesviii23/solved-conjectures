# Stelzer and Yong, Conjecture 5.8

Ada Stelzer and Alexander Yong, [RSK as a linear operator](https://doi.org/10.1007/s00029-026-01191-5), Selecta Mathematica 32 (2026), article 88, Conjecture 5.8. The same question appears in Ada Mead Stelzer, [Gröbner Crystal Structures](https://drive.google.com/file/d/1qOUxqTuWbgRc9CzaTZZLFj1iXOyV7Rz2/view), Conjecture 6.62, page 153.

Let $\sigma$ and $\pi$ be positive integer lists of the same positive sum $d$. Order the two sides so that $\ell(\sigma)\le\ell(\pi)$. The pair is reduced if $\max\sigma+\max\pi\le d$. A reduced pair is triangular if $\ell(\sigma)=2$ and $\sigma_1=\pi_1$.

The weight space has one basis monomial $z^A$ for each nonnegative integer matrix $A$ with row sums $\sigma$ and column sums $\pi$. Apply the Robinson–Schensted–Knuth correspondence to $A$. For each column of the two resulting tableaux, take the minor with those row and column indices. The product of the minors is the image of $z^A$ under the RSK operator $T_{\sigma,\pi}$.

Must the RSK operator of every reduced nontriangular pair have a noninteger eigenvalue?
