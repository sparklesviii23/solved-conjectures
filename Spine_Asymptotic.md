# A boundary limit for periodic common-spine pairs

This analysis concerns the sharp boundary n=3k+3 of Fischer's Conjecture 2 ([paper](https://doi.org/10.1007/s00026-024-00725-y)). The reference alignment is fixed throughout.

Take a pair of rooted trees on the same p labelled leaves, with p≥4. Make m disjoint copies and attach them in order to corresponding places in a common spine on both trees. Permit r additional fixed common leaves at the end, with r bounded as m grows. Children are joined by the binary Fitch rule. A joint state is a pair of Fitch root sets, so there are nine states. The incoming spine state before the first block is the pair of ambiguous sets.

For each local assignment, let a be the reference score increment from the new block and its join with the incoming spine. Let b be the rival increment. Let M(s,t) be the 9×9 matrix whose row-to-column weight for that assignment is 2^(-p) exp(sa+t(b-a)). Summing over the independent block assignments gives exactly the joint generating function. This representation also supports polynomial multiplication to retain exact counts and the first moment of the rival score at each reference score.

## Perron eigenvalue and the boundary

At s=t=0 the transfer matrix is stochastic. Two all-zero blocks send every starting state to the joint zero state. This state has a self-loop, so the unique recurrent class is aperiodic and the eigenvalue one is simple. A single mutant in a tip attached directly to neither block root yields a score-one self-loop at joint zero. It and the score-zero all-zero loop ensure span one for the reference score on that class. Indeed equality in the modulus bound for a twisted transfer would force the two loop weights to have the same phase.

Let λ(s,t) be the eigenvalue through one and g(s)=∂_t log λ(s,t)|_{t=0}. Let A_r(s,t) be the boundary factor from the initial and final states. The generating function has a leading term A_r(s,t)λ(s,t)^m with an exponentially smaller remainder in a neighborhood of the origin. The first marginal is topology independent. Its generating polynomial on n leaves is 2S_n(x)+2xS_(n-1)(x), where S_n(x)=(q^n-q_-^n)/(q-q_-) and q,q_- solve q²-q-2x=0. Here x=exp(s). It follows that

- λ(s,0)=(q(exp(s))/2)^p.
- μ=∂_s log λ(0,0)=p/3.
- σ²=∂²_s log λ(0,0)=2p/27.
- κ₃=∂³_s log λ(0,0)=-2p/81.
- ∂_s log A_r(0,0)=r/3-2/9, from the leading factor (q+1)/(2q-1).

The two marginal score histograms are equal, so the full unconditioned score difference is zero for each m. This gives g(0)=0 and ∂_t log A_r(0,0)=0 by comparing the linear-in-m and constant terms.

## Coefficient limit

Let α=k-mμ. Fourier inversion for the coefficient of the reference score uses s=iθ/√m near the origin. The tilted transfer outside this neighborhood gives an exponentially small error away from zero and a Gaussian tail near zero. The reference integrand, after cancellation of the linear phase, has leading factor A_r(0,0) exp(-σ²θ²/2). Its term of order 1/√m relative to that factor is

```
iθ(∂_s log A_r(0,0)-α) + (iθ)^3 κ₃/6 .
```

The score-difference integrand multiplies this by the expansion
```
√m iθ g'(0) + (iθ)^2 g''(0)/2 + o(1)
```
on each fixed bounded θ interval. Taylor expansion with a growing logarithmic cutoff and the Gaussian tail justify term-by-term integration. The leading odd term integrates to zero. Applying the Gaussian second and fourth moments and dividing by the reference coefficient gives

```
lim mean_margin =
    g'(0)(α-∂_s log A_r(0,0))/σ²
    - g''(0)/(2σ²) + g'(0)κ₃/(2σ⁴).
```

At n=3k+3 we have α=r/3-1, so the limit simplifies to
```
lim mean_margin = -(17g'(0)+9g''(0))/(18σ²).
```

This gives eventual boundary positivity for any fixed block pair with 17g'(0)+9g''(0)<0. The formula holds along any subsequence on this boundary with bounded common filler. There are only finitely many possibilities for its size.

The two derivatives can be computed exactly by expanding M(s,0) and ∂_t M(s,0) through s², solving two systems for the left and right eigenvectors, and using g(s)=(l M_t r)/(λ l r). The normalized finite boundary calculation in `joint_spine.py` independently uses exact integer transfer coefficients for each k. Scalar Sankoff checks its block tables and small full-tree instances.

| Block pair | Limiting mean margin |
|---|---:|
| Quartet swap | 0.4687500000 |
| Six-tip braid | 0.5065111096 |
| Cherry-block swap | 0.01439460394 |
| Cherry re-pairing | 0.5222798561 |
| 12-leaf NNI trap block | 0.1944187207 |
| 15-leaf NNI trap block | 0.2994632591 |
| 16-leaf NNI trap block | 0.3132759214 |

For the trap blocks, the specified anchor leaf is removed and its incident vertex is used as the attachment. Exact rational results are in `spine_asymptotic_run.txt`. These limits establish the eventual sign along these periodic families. Their finite exact runs through k=100 give separate bounded evidence.
