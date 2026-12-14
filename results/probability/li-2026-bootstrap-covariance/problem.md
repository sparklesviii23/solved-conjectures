# Mean squared error of iterated bootstrap estimators for Gaussian covariance functionals

**Minghao Li (2026) · Bootstrap chain bias reduction**

Let $E$ be a separable real Banach space. Let $X_1,\ldots,X_n$ be independent centered Gaussian observations with covariance $\Sigma\ne0$, $\|\Sigma\|\le1$ and effective rank $r=\mathbb E\|X_1\|^2/\|\Sigma\|\le n$. Use the uncentered sample covariance $\widehat\Sigma=n^{-1}\sum_i X_i\otimes X_i$.

On Gaussian covariances set $Tg(A)=\mathbb E_A g(\widehat\Sigma)$ and $f_k=\sum_{j=0}^k(I-T)^j f$. For each $s>2$, does a choice of $k$ depending only on $s$ give

$$\mathbb E_\Sigma |f_k(\widehat\Sigma)-f(\Sigma)|^2\le C_s\max\{1/n,(r/n)^s\}$$

uniformly over this model and real functions with operator-norm Hölder smoothness $\|f\|_{C^s}\le1$ on bounded symmetric operators from $E^*$ to $E$?

This is the rate question in index V4791. The source discusses bootstrap bias reduction in Chapter 1 of [Functional Estimation in High-Dimensional and Infinite-Dimensional Models](https://repository.gatech.edu/bitstreams/c6edbca5-3ec1-47b0-aeb7-c56acbdac507/download), printed pp. 6–9, especially p. 9. The formula above specifies the alternating signs and the target. It asks for a risk bound.
