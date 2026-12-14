# Conjecture 1 on canonical information bottlenecks

For a finite joint law of $X,Y$, define the information curve by

$$
F(\lambda)=\max\{I(Y;T):T-X-Y,\ I(X;T)\le\lambda,\ |T|\le |X|+1\}.
$$

Assume strict concavity on $[0,H(X)]$. A canonical bottleneck has positive output weights and distinct posterior distributions $q(X\mid t)$.

1. At a fixed rate budget, must all canonical maximizers give the same output law and posterior channel up to relabeling?
2. Must each such posterior channel map distinct probability distributions on the output alphabet to distinct distributions on the input alphabet?

Hippolyte Charvin, Nicola Catenacci Volpi and Daniel Polani, [*Exact and Soft Successive Refinement of the Information Bottleneck*](https://doi.org/10.3390/e25091355), Entropy 25 (2023), 1355. See Section 1.3.2 and Appendix D, Conjecture 1.
