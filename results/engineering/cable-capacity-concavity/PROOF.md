# Proofs

These are the full proofs. The [paper](paper.pdf) gives the same proofs with more explanation, examples and tables.

## 1. Model

All powers are divided by the constant total output power $`P`$ of one amplifier. They have no unit.

- There are $`K`$ channels and $`N`$ spans. Channel $`k`$ gets the share $`p_k`$ of the power at launch, and $`\sum_k p_k=1`$.
- Frequency bin $`b`$ has a fixed gain $`a_b>0`$ per span. Channel $`k`$ has the gain $`a_k`$. Some bins can be empty.
- One span does three things in sequence. It adds noise $`c>0`$ to each bin. It multiplies bin $`b`$ by $`a_b`$. It multiplies all powers by one common factor, so that the total power is 1 again.
- $`\mathrm{SNR}_k`$ is the signal power divided by the noise power in channel $`k`$ after $`N`$ spans.
- $`C=\sum_k\log_2(1+\mathrm{SNR}_k)`$ and $`F=C\ln 2`$.

A factor that is common to all gains has no effect. In Sections 1 to 12, the gains do not depend on $`p`$. The model has no Kerr nonlinearity and no Raman tilt.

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

## 9. Theorem C: one peak over all profiles

**Statement.** Let $`r v_k q_j\le M_{kj}\le v_k q_j`$ as in Theorem B. Put $`S_0=r^2/(K\max_k M_{kk})-1`$. Assume that $`S_0>0`$, that $`S_0`$ satisfies (i), and that it satisfies (ii) with strict inequality. Then $`C`$ has exactly one local maximum over all launch profiles. There, $`\mathrm{SNR}_k\ge S_0`$ for each $`k`$.

**Proof.** *Step 1.* Let $`p`$ be a local maximum. The derivative of $`F`$ is

```math
\frac{\partial F}{\partial p_j}=\frac{1}{p_j+\ell_j}-\lambda_j,\qquad \lambda_j=\sum_k M_{kj}\frac{p_k}{\ell_k(p_k+\ell_k)}.
```

A common factor in $`p`$ does not change $`F`$, so $`\sum_j p_j\,\partial F/\partial p_j=0`$. Therefore $`\partial F/\partial p_j\le 0`$ for each $`j`$, with equality if $`p_j>0`$.

*Step 2.* Let $`T=\sum_j q_j p_j`$, $`\pi_j=q_j p_j/T`$, $`\Lambda=\sum_k v_k p_k/(\ell_k(p_k+\ell_k))`$ and $`A=1/(\Lambda T)`$. The bounds on $`M`$ give $`r q_j\Lambda\le\lambda_j\le q_j\Lambda`$. By step 1, $`p_j+\ell_j\ge 1/\lambda_j`$, with equality if $`p_j>0`$. Hence $`\pi_j+q_j\ell_j/T\ge A`$ and $`\pi_j\le A/r`$ for each $`j`$. Since $`\sum_j\pi_j=1`$, it follows that $`A\ge r/K`$. Also, $`q_j\ell_j/T\le v_j q_j\le M_{jj}/r`$. Hence

```math
\pi_j\ge\frac{r}{K}-\frac{M_{jj}}{r}.
```

This is positive, because $`S_0>0`$.

*Step 3.* Since $`\ell_j\le v_j T`$,

```math
\mathrm{SNR}_j\ge\frac{\pi_j}{v_j q_j}\ge\frac{r\,\pi_j}{M_{jj}}\ge\frac{r^2}{K M_{jj}}-1\ge S_0.
```

Each local maximum is therefore in $`R_{S_0}`$.

*Step 4.* $`F`$ is continuous on a closed and bounded set, so a maximum exists. Suppose that there are two different local maxima. Both are in the convex set $`R_{S_0}`$, where $`F`$ is concave in $`u`$. Each is a maximum on the segment between them, so $`F`$ is constant there. As in Corollary 5, the two profiles are equal. This is a contradiction. ∎

`verify_peaks.py` checks the conditions with exact fractions for six 40-channel links with 12 spans: tilt and narrow peak, with 0.5, 1.0 and 1.3 dB per amplifier.

## 10. Proposition 6: small unevenness

**Statement.** Fix $`K`$, $`N`$, $`c`$ and the number of bins. There is a $`\delta>0`$ such that $`C`$ is concave on the set of launch profiles if $`|a_b-1|<\delta`$ for each bin.

**Proof.** For $`a_b=1`$, each $`\ell_k`$ equals one constant $`\ell>0`$ on the set of launch profiles. For a direction $`d`$ with $`\sum_k d_k=0`$ and $`|d|=1`$, the second derivative of $`F`$ is $`-\sum_k d_k^2/(\ell+p_k)^2\le-1/(\ell+1)^2`$. It depends continuously on $`a`$, $`p`$ and $`d`$. The set of all such $`p`$ and $`d`$ is closed and bounded. The second derivative therefore stays negative for all $`a`$ sufficiently near 1. ∎

## 11. Lemma 7: trap test

**Statement.** Let $`e_1`$ be the profile with all power in channel 1. If $`M_{j1}M_{1j}>M_{11}(1+M_{11})`$ for each $`j\ne 1`$, then $`e_1`$ is a strict local maximum of $`C`$.

**Proof.** At $`e_1`$, $`\ell_j=M_{j1}`$. The derivative in Section 9 gives, for $`j\ne 1`$,

```math
\frac{\partial F}{\partial p_j}(e_1)=\frac{1}{M_{j1}}-\frac{M_{1j}}{M_{11}(1+M_{11})}<0,
```

and $`\partial F/\partial p_1=0`$. $`F`$ has continuous first derivatives near $`e_1`$. A nearby profile has $`p_j=h_j\ge 0`$ for $`j\ne 1`$ and $`p_1=1-\sum_j h_j`$. For some $`g>0`$, the change of $`F`$ is at most $`-g\sum_j h_j`$ plus a term that is small compared with $`\sum_j h_j`$. It is negative for small $`h\ne 0`$. ∎

## 12. Theorem D: any unevenness can give a false peak

**Statement.** Let channel 1 have the gain $`x>1`$. Let $`m\ge 2`$ other channels have the gain 1, and let all remaining bins have gains in $`(0,1]`$. For each sufficiently small $`c`$, there is an $`N`$ for which $`e_1`$ is a strict local maximum of $`C`$, but not a global maximum.

**Proof.** Let $`B`$ be the number of bins. Let $`N\ge 2`$ be the smallest integer with $`c x^{N-1}\ge 3N`$. As $`c\to 0`$, $`N`$ grows without limit, but only as a multiple of $`\ln(1/c)`$. Thus $`cN\to 0`$. For small $`c`$, the choice of $`N`$ gives $`c x^{N-2}<3(N-1)`$, so $`c x^N<3x^2N`$.

*Step 1: $`e_1`$ is a strict local maximum.* A common factor in the gains does not change $`M`$. In this step, divide all gains by $`x`$. Channel 1 then has gain 1, and all others have gains of at most $`1/x`$. For $`e_1`$, the recursion of Lemma 1 gives $`1\le s_i\le 1+Bc\sum_{l<i}s_l`$, so $`1\le s_i\le(1+Bc)^i\le e^{BcN}`$. Hence $`M_{11}\le cNe^{BcN}`$. The last term of $`M_{j1}`$ gives $`M_{j1}\ge c x^{N-1}`$. The first term of $`M_{1j}`$ gives $`M_{1j}\ge c`$. For small $`c`$,

```math
M_{j1}M_{1j}\ge c^2x^{N-1}\ge 3cN>cNe^{BcN}\left(1+cNe^{BcN}\right)\ge M_{11}(1+M_{11}).
```

Lemma 7 applies.

*Step 2: another profile is better.* Use the original gains. Let $`q`$ give the power $`1/m`$ to each of the $`m`$ channels with gain 1. Then $`s_i\le 1+Bc\sum_{l=1}^{i}x^{i-l+1}s_{l-1}`$. Put $`h_i=x^{-i}s_i`$, so $`h_i\le x^{-i}+Bc\sum_{l<i}h_l`$. The discrete Gronwall inequality gives

```math
s_i\le 1+D c x^i,\qquad D=\frac{Bx}{x-1}e^{BcN}.
```

For each of the $`m`$ channels,

```math
\ell(q)=c\sum_{i=0}^{N-1}s_i\le cN+\frac{D c^2x^N}{x-1}\le G\,cN,\qquad G=1+\frac{3Dx^2}{x-1}.
```

$`G`$ stays bounded as $`c\to 0`$. Thus $`F(q)\ge m\ln\frac{1}{mGcN}`$. Since $`M_{11}\ge cN`$, $`F(e_1)\le\ln(1+\frac{1}{cN})`$. The difference $`F(q)-F(e_1)`$ is at least $`(m-1)\ln\frac{1}{cN}`$ minus a bounded number. It is positive for small $`c`$, because $`m\ge 2`$. ∎

A concave or quasi-concave function has no strict local maximum that is not global. The conjecture is therefore false as a general statement. `verify_peaks.py` gives four examples with exact fractions.

## 13. Proposition 8: gain that depends on the load

**Model.** The net gain of bin $`b`$ over one span is $`g_b(\nu)=\exp(\alpha_b+\beta_b\nu)`$ with $`\beta_b>0`$. After each span, $`\nu`$ takes the value for which the total output power is 1. Equal values of $`\beta_b`$ give the model of Section 1.

**Statement.** Take 40 channels, 39 empty bins and $`c=42846\times 10^{-9}`$. Channels and empty bins alternate in the bins $`b=0,\dots,78`$, and channel 1 is in bin 0. Let $`\alpha_0=\Delta\ln(10)/10`$, $`\alpha_b=0`$ for $`b>0`$, and $`\beta_b=1+\sigma(2b/78-1)`$. For $`(N,\Delta,\sigma)`$ equal to $`(12,5,0.3)`$, $`(50,1,0.3)`$, $`(50,1,0)`$ and $`(100,0.5,0.3)`$, the profile $`e_1`$ is a strict local maximum of $`C`$, but not a global maximum.

**Proof (computer-assisted).** Let $`S_i`$ be the signal power in channel $`k`$ after $`i`$ amplifiers. Gain does not change the ratio of noise to signal, and each span adds $`c/S_i`$ to it. For any gain law,

```math
\frac{1}{\mathrm{SNR}_k}=c\sum_{i=0}^{N-1}\frac{1}{S_i}.
```

Move a small power from channel 1 to channel $`j`$. The derivative of $`F`$ at $`e_1`$ is

```math
\Big(c\sum_{i=0}^{N-1}\frac{1}{Y_i}\Big)^{-1}-\frac{R_1'}{R_1(1+R_1)},\qquad R_1=\frac{1}{\mathrm{SNR}_1},
```

where $`Y_i`$ is the net gain of channel $`j`$ over the first $`i`$ spans at $`e_1`$. The chain rule gives $`R_1'`$. The condition of constant output power gives the derivative of $`\nu`$. The function `load()` in `verify_peaks.py` encloses each $`\nu`$ between two values with certified signs, and computes all quantities in interval arithmetic. All 39 derivatives are certified negative in each case. As in Lemma 7, $`e_1`$ is a strict local maximum. The program also certifies that equal power in the other 39 channels gives a higher capacity. ∎

All inequalities are strict. They stay true for sufficiently small changes of $`\alpha_b`$, $`\beta_b`$ and $`c`$.

## 14. What is not proved

- The measured link of the source paper is not modelled.
- Between the range of Theorem C and the range of the traps, the number of peaks is not known.
- Theorems A to D use a fixed gain shape. The load-dependent result is a set of certified examples.
- The proofs have not been formalized or externally reviewed.
