# Proofs

These are the full proofs. The [paper](paper.pdf) gives the same proofs with more explanation, examples and tables.

## 1. Model

All powers are divided by the constant total output power $`P`$ of one amplifier. They have no unit.

- There are $`K`$ channels and $`N`$ spans. Channel $`k`$ gets the share $`p_k`$ of the power at launch, and $`\sum_k p_k=1`$.
- Frequency bin $`b`$ has a fixed gain $`a_b>0`$ per span. Channel $`k`$ has the gain $`a_k`$. Some bins can be empty.
- One span does three things in sequence. It adds noise $`c>0`$ to each bin. It multiplies bin $`b`$ by $`a_b`$. It multiplies all powers by one common factor, so that the total power is 1 again.
- $`\mathrm{SNR}_k`$ is the signal power divided by the noise power in channel $`k`$ after $`N`$ spans.
- $`C=\sum_k\log_2(1+\mathrm{SNR}_k)`$ and $`F=C\ln 2`$.

A factor that is common to all gains has no effect. The gains do not depend on $`p`$. The model has no Kerr nonlinearity and no Raman tilt.

## 2. Lemma 1: exact formula

**Statement.** There is a $`K\times K`$ matrix $`M`$ with positive entries, which depends only on $`a`$, $`c`$ and $`N`$. For each launch profile $`p`$,

```math
\mathrm{SNR}_k=\frac{p_k}{\ell_k(p)},\qquad \ell_k(p)=\sum_j M_{kj}p_j.
```

**Proof.** Let $`G_i`$ be the product of the first $`i`$ common factors. Put $`s_i=1/G_i`$ and $`s_0=\sum_k p_k`$. After amplifier $`i`$, the signal in channel $`k`$ is $`G_i a_k^i p_k`$. The noise that was added before amplifier $`l`$ has become $`c\,a_b^{i-l+1}G_i s_{l-1}`$ in bin $`b`$. The total power is 1, so

```math
s_i=\sum_k a_k^i p_k+\sum_{l=1}^{i}c\Big(\sum_b a_b^{i-l+1}\Big)s_{l-1}.
```

By induction, each $`s_i`$ is linear in $`p`$ with positive coefficients. At the end of the link,

```math
\mathrm{SNR}_k=\frac{p_k}{c\sum_{l=1}^{N}a_k^{1-l}s_{l-1}(p)}.
```

The denominator is linear in $`p`$ with positive coefficients. ∎

If all $`p_k`$ are multiplied by one common factor, $`F`$ does not change. The condition $`\sum_k p_k=1`$ is therefore only a choice of scale.

## 3. Proposition 2: flat gain

**Statement.** If all bins have the same gain, $`C`$ is concave on the set of launch profiles.

**Proof.** Take $`a_b=1`$ for all $`b`$. Each $`s_i`$ is a constant times $`\sum_k p_k`$. Each $`\ell_k`$ is therefore a positive constant on the set of launch profiles. Each term $`\log_2(1+p_k/\ell_k)`$ is concave, and so is the sum. ∎

## 4. Proposition 3: uneven gain

**Statement.** For some $`K`$, $`N`$, $`a`$ and $`c`$, the function $`C`$ is not concave on the set of launch profiles.

**Proof.** Let $`\Phi=\prod_k(1+\mathrm{SNR}_k)=2^C`$. If $`C`$ is concave, then $`\Phi(\frac{p+q}{2})^2\ge\Phi(p)\Phi(q)`$ for all $`p`$ and $`q`$. Take $`K=2`$, $`N=12`$, $`a=(3/2,1)`$, $`c=1/500`$, $`p=(1/4,3/4)`$, $`q=(19/20,1/20)`$, and no empty bins. The span-by-span recursion of Section 1 in exact fractions gives

```math
\frac{\Phi(\frac{p+q}{2})^2}{\Phi(p)\Phi(q)}=0.977862\ldots<1.
```

This contradicts concavity. ∎

`verify.py` computes this ratio with exact fractions. It also gives two 40-channel examples with 12 spans. Their ratios are 0.239273... without empty bins and 0.249316... with 39 empty bins.

## 5. Lemma 4: second derivative in dB power

Write $`u_k=\ln p_k`$. The power in dB is $`u_k`$ multiplied by $`10/\ln 10`$. Let $`W_{kj}=M_{kj}p_j/\ell_k`$. Each row of $`W`$ is positive and sums to 1. For a direction $`d`$, let $`m_k`$ and $`\mathrm{Var}_k`$ be the mean and the variance of $`d_1,\dots,d_K`$ with the weights of row $`k`$. Let $`g_k=\mathrm{SNR}_k/(1+\mathrm{SNR}_k)`$.

**Statement.** Along $`d`$, the second derivative of $`F`$ is

```math
\sum_k g_k\left[\frac{(d_k-m_k)^2}{1+\mathrm{SNR}_k}-\mathrm{Var}_k\right].
```

Also, $`\ln\mathrm{SNR}_k`$ is concave in $`u`$. For all numbers $`t_k`$, the set where $`\mathrm{SNR}_k\ge t_k`$ for each $`k`$ is therefore convex in $`u`$.

**Proof.** By Lemma 1, $`\ln\mathrm{SNR}_k=u_k-\ln\sum_j M_{kj}e^{u_j}`$. Its first derivative along $`d`$ is $`d_k-m_k`$. Its second derivative is $`-\mathrm{Var}_k\le 0`$. The function $`\ln(1+e^y)`$ has first derivative $`g=e^y/(1+e^y)`$ and second derivative $`g/(1+e^y)`$. The chain rule gives the formula. ∎

## 6. Theorem A

**Statement.** $`F`$ is concave in $`u`$ on the convex set where $`(1+\mathrm{SNR}_k)^2\ge 1+1/M_{kk}`$ for each $`k`$.

**Proof.** Put $`w=W_{kk}=M_{kk}\mathrm{SNR}_k`$, so $`0<w<1`$. The number $`m_k-d_k`$ is the sum of $`W_{kj}(d_j-d_k)`$ over $`j\ne k`$. These weights sum to $`1-w`$. The Cauchy–Schwarz inequality gives

```math
(d_k-m_k)^2\le(1-w)\sum_j W_{kj}(d_j-d_k)^2=(1-w)\left[\mathrm{Var}_k+(d_k-m_k)^2\right].
```

Thus $`(d_k-m_k)^2\le\mathrm{Var}_k(1-w)/w`$. Term $`k`$ in Lemma 4 is at most zero if $`1/w-1\le 1+\mathrm{SNR}_k`$. This is the same as $`\mathrm{SNR}_k(2+\mathrm{SNR}_k)\ge 1/M_{kk}`$, which is the stated condition. ∎

## 7. Theorem B

**Statement.** Let $`v`$ and $`q`$ be positive vectors and $`0<r\le 1`$, with $`r v_k q_j\le M_{kj}\le v_k q_j`$ for all $`k`$ and $`j`$. Let $`S>0`$ satisfy

- (i) $`1+S\ge 2(1-r)/r`$, and
- (ii) $`S(1+S)\ge 2/(K r^2\min_k M_{kk})`$.

Then $`F`$ is concave in $`u`$ on the convex set $`R_S`$ where $`\mathrm{SNR}_k\ge S`$ for each $`k`$.

**Proof.** Let $`T=\sum_j q_j p_j`$ and $`\pi_j=q_j p_j/T`$. Let $`\mu`$ and $`V`$ be the mean and the variance of $`d`$ with weights $`\pi`$.

*Step 1.* Since $`\ell_k\le v_k T`$, each weight satisfies $`W_{kj}\ge r\pi_j`$. If $`r<1`$, write row $`k`$ of $`W`$ as $`r\pi+(1-r)\rho`$, where $`\rho`$ is a set of weights with mean $`\mu'`$. The variance of this mixture is at least $`rV+r(1-r)(\mu'-\mu)^2`$. Also, $`m_k-\mu=(1-r)(\mu'-\mu)`$. Therefore

```math
\mathrm{Var}_k\ge rV+\frac{r}{1-r}(m_k-\mu)^2.
```

If $`r=1`$, then $`m_k=\mu`$ and $`\mathrm{Var}_k=V`$, and the terms with $`m_k-\mu`$ below are absent.

*Step 2.* Use $`(d_k-m_k)^2\le 2(d_k-\mu)^2+2(m_k-\mu)^2`$. Term $`k`$ in Lemma 4 is at most

```math
\frac{2g_k}{1+\mathrm{SNR}_k}(d_k-\mu)^2+g_k\left[\frac{2}{1+\mathrm{SNR}_k}-\frac{r}{1-r}\right](m_k-\mu)^2-r g_k V.
```

Condition (i) makes the square bracket at most zero.

*Step 3.* Put $`t_k=g_k/(1+\mathrm{SNR}_k)`$. Since $`\sum_k\pi_k(d_k-\mu)^2=V`$, the sum of $`2t_k(d_k-\mu)^2`$ is at most $`2V\max_k(t_k/\pi_k)`$. From $`\ell_k\ge r v_k T`$ it follows that $`\mathrm{SNR}_k\le\pi_k/(r v_k q_k)`$. Also, $`v_k q_k\ge M_{kk}`$. Hence

```math
\frac{t_k}{\pi_k}=\frac{\mathrm{SNR}_k}{(1+\mathrm{SNR}_k)^2\pi_k}\le\frac{1}{(1+S)^2\,r\min_j M_{jj}}.
```

*Step 4.* Since $`\sum_k g_k\ge KS/(1+S)`$, the second derivative is at most

```math
V\left[\frac{2}{(1+S)^2\,r\min_j M_{jj}}-\frac{rKS}{1+S}\right].
```

Condition (ii) makes this at most zero. ∎

## 8. Corollary 5: one peak in the region

**Statement.** Assume strict inequality in (ii). Let $`p^{\ast}`$ be a launch profile in the interior of $`R_S`$, and a local maximum of $`C`$. Then $`C(p^{\ast})>C(p)`$ for each other launch profile $`p`$ in $`R_S`$.

**Proof.** A common factor in $`p`$ does not change $`C`$, so $`p^{\ast}`$ is also a local maximum in the space of $`u`$. A local maximum of a concave function on a convex set is a global maximum on that set. Suppose that $`p`$ in $`R_S`$ has the same capacity. Then $`F`$ is constant on the segment between the two points in $`u`$, and its second derivative there is zero. By step 4 with strict inequality, $`V=0`$, so all $`d_k`$ are equal. The two profiles differ by a common factor, and both sum to 1. They are equal. ∎

## 9. What is not proved

- The proofs do not cover profiles outside $`R_S`$. More than one peak over all profiles is not excluded.
- The proofs do not cover a gain shape that depends on the launch profile.
- The proofs have not been formalized or externally reviewed.
