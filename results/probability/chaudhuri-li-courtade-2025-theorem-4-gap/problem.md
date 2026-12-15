# Chaudhuri, Li and Courtade, the question after Theorem 4

Syomantak Chaudhuri, Jerry Li and Thomas A. Courtade, [Robust Estimation Under Heterogeneous Corruption Rates](https://openreview.net/pdf/1f23faea94357d9c1e7e91419a660f29dc0e3683.pdf), NeurIPS 2025, Definitions 1 and 2, Theorem 4 and Section 5.

The clean observations are independent draws from $N(\mu,I_d)$. Index $i$ has a known corruption probability $\lambda_i$. The independent flags are hidden. The outliers may depend on all clean samples and flags.

Write $N(t)=|\{i:\lambda_i\le t\}|$ and $f=\min_{0\le t\le1}(t^2+d/N(t))$, with division by zero giving infinity.
For sufficiently small $f$, the stated bounds for the minimax squared Euclidean error at failure probability $1/5$ differ by a factor of $\sqrt d$.

Determine the rate up to universal constants and give an estimator that attains it.
