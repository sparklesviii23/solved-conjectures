# Conjecture 2 on information combining for a fair bit

Let $X$ be uniform on $\{0,1\}$. The finite outputs $U,V$ are conditionally independent given $X$. Fix $I(X;U)=c$ and $I(X;V)=d$, with $c,d\in(0,1)$ bits.

For a Z channel, $\Pr(Z_a=1\mid X=x)=ax$. Choose $a,b$ so that

$$
h_2(a/2)-h_2(a)/2=c,\qquad h_2(b/2)-h_2(b)/2=d.
$$

Generate $Z_a,Z_b$ independently given $X$. Must $I(U;V)\ge I(Z_a;Z_b)$ for every finite pair of output alphabets?

Michael Dikshtein, Or Ordentlich and Shlomo Shamai (Shitz), [*The Double-Sided Information Bottleneck Function*](https://doi.org/10.3390/e24091321), Entropy 24 (2022), 1321, Section 3.1, Remark 5 and Conjecture 2.
