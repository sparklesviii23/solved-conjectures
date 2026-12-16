# Ledoux’s conjecture and del Barrio et al., Problem 3 - A distributional limit for empirical optimal transport

Let $P$ be uniform probability on $[0,1]^2$. Take independent $X_1,\ldots,X_n$ with distribution $P$ and put

$$
P_n=\frac1n\sum_{i=1}^n\delta_{X_i}.
$$

Use the quadratic transport cost

$$
T_2(P_n,P)=W_2^2(P_n,P)
=\inf_{\pi}\int |x-y|^2\,d\pi(x,y)
$$

over couplings of the two measures. Does $n(T_2(P_n,P)-\mathbb E T_2(P_n,P))$ converge weakly to a centered random variable? What is the law?

The source also asks about other dimensions. The proof treats the uniform probability measure on each unit cube with the same centering and factor $n$.

## Source

Eustasio del Barrio, Alberto González-Sanz, Jean-Michel Loubes and David Rodríguez-Vítores, [Distributional Limit Theory for Optimal Transport](https://arxiv.org/abs/2505.19104v2), Section 7, Problem 3, equation (42), page 29. The authors attribute the square conjecture to Michel Ledoux, *Optimal matching of random samples and rates of convergence of empirical measures* (2023).
