# 199 · Chaudhuri, Li and Courtade, Theorem 4 gap - Gaussian mean estimation under heterogeneous adaptive corruption

**Status: Proved**

In the small-error regime, the minimax squared error at 80% confidence has order

$$
f(\lambda,d)=\min_{0\le t\le1}\left(t^2+\frac{d}{|\{i:\lambda_i\le t\}|}\right).
$$

The constants are independent of the dimension. The estimator selects a threshold and uses medians of one-dimensional projections.

## Scope

The result uses the adaptive model in Definition 1.
The corruption flags are independent. The outliers can depend on the clean observations.
The proof gives no matching lower bound for outliers chosen in advance.

## Proof

The lower bound pairs two means by reflection about the posterior mean from the more reliable observations.
The remaining observations can have the same conditional distribution under both means.
This removes the factor of $\sqrt d$ in the earlier gap.
The paper also gives the corresponding lower bound for Gaussian regression with positive definite design covariance.

## Files

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Arithmetic checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder.
The checks test the scalar bounds and the construction of a common distribution on finite examples.
