# Supplement: bounded bias-dependent shape in the two-pixel model

**Pomirleanu Vlad-Andrei**

This supplement concerns the calibrated phase slope $m$, not detection of axions. It extends the stable-profile model in the main paper to profiles that may respond to the chosen bias. Its conclusions are written analytic proofs; the Lean file formalizes discrete interpolation arithmetic from the main paper, not the statistical results in this supplement.

## Model and result

Keep ordered disjoint finite windows $U,V$, positive separation $d$, maximum separation $D$, a compact slope prior $I$, and a usable calibrated bias interval containing $J=I+[-h_0,h_0]$ with $D(|I|+h_0)<\pi/2$. Quadrature count means are uniformly bounded and the two window estimates are independent conditional on the packet state. The common scalar phase within a packet may depend on the bias. The science-path amplitude profiles are nonnegative, with uniform positive mass and finite density bounds on each window. For lower bounds, the class contains smooth positive-mass profiles supported strictly inside their pixels, with slack in the guards.

At packet $s$, a reference $A_s^0$ is set before the independent current bias assignment. The actual profile $A_{s,b}$ may then depend arbitrarily on $b$, with
$\|A_{s,b}-A_s^0\|_{L^1(U\cup V)}\leq\eta$.
The reference itself may drift predictably based on the past. Assume measurable profiles and uniform fourth moments for the signed packet score (these hold for the bounded conditional Poisson channels in the main paper). The result below is for outcome-independent exposure design, including independent randomization over preset bias values. It does not impose this restriction on the estimator.

Let $R_T=T^{-1/2}+(\eta/T)^{1/3}$ and keep $\eta$ in a fixed bounded range. The continuum nonadaptive minimax RMS is $\Theta(R_T)$. To attain that rate using $K$ distinct predetermined bias values, the optimal order is
$$
K=\Theta\!\left(\max\!\left\{\frac{\log T}{\log\log T},\frac{\eta}{R_T}\right\}\right).
$$
More precisely, a fixed-menu outcome-independent design achieves
$O(R_T+\eta/K+\exp[-cK\log(K+1)])$.
Each term is necessary up to constants, with potentially different constants in the exponential.

## Upper bound

For the stable-in-bias reference profile, the expected signed score is a positive mixture of $\sin((m-b)(z-y))$ under the product density on $V\times U$. Its derivative in $b$ is at most $-\kappa<0$ throughout $J$, uniformly in the reference. The difference between the actual and reference scores at $b$ has magnitude at most $C\eta|m-b|$: use the product-density difference in $L^1$, the upper amplitude masses and $|\sin u|\leq|u|$. Symmetric averaging of the reference score over a fixed even, nonnegative probability kernel $k_h$ supported in $[-h,h]$ preserves its zero at $m$ and the same derivative bound. We use a scaled fixed bounded kernel.

For a degree parameter $q$, take $N=4q+1$ uniform nodes in the angle coordinate of the cosine map onto $J$. Use the interpolation kernel
$$
V_q(\theta)=\sum_{k\in\mathbb Z} a(k/q)e^{ik\theta},
$$
where $a$ is even, $C^4$, equals one on $[-1,1]$, and vanishes outside $[-2,2]$. Discrete orthogonality gives exact reproduction for degree at most $q$ in the bias: the combined Fourier frequencies from kernel and signal are bounded by $3q<N$. Four summations by parts, using $\sum_k|\Delta^4 a(k/q)|=O(q^{-3})$, give
$|V_q(\theta)|\leq Cq(1+q\,\mathrm{dist}(\theta,2\pi\mathbb Z))^{-4}$.
Thus the normalized sampled weights $w_j(b)$ satisfy $\sum_j|w_j(b)|\le C$ and
$\sum_j|w_j(b)|\,|b_j-b|\le C/q$, by summing in angular shells and using the cosine Lipschitz bound. In particular, with $W_j(t)=\int k_h(b-t)w_j(b)\,db$ and $h\geq 1/q$, one has $\sum_j|W_j|\leq C$ and $\max_j|W_j|\leq C/(Nh)$; the latter follows from the bounded integral of $|V_q|$ and the bounded Jacobian of the cosine map. The analytic reference score has a factorial Taylor remainder, so its interpolated smoothed score differs from its exact smoothed score by $\epsilon_q\leq(C/q)^q$ after enlarging a fixed constant.

Draw a uniform node index $J_s$ independently before each packet, without consulting previous outcomes. At software candidate $t$ use the mean of $NW_{J_s}(t)Y_s$, where $Y_s$ is the signed packet score. Before the draw its conditional expectation equals the weighted sum of the actual bias-dependent means. That sum differs from the smoothed reference score by at most
$C\eta(|t-m|+h+1/q)+C\epsilon_q$,
by splitting distances through the smoothing interval and then using the first absolute moment of the weights. The time average of the reference scores still has exact root $m$ and the same restoring slope, even when random. For $\eta$ below a fixed small constant, the effective sign and restoring slope therefore hold outside a band of half-width $C(\eta h+\eta/q+\epsilon_q)$. For larger constant $\eta$, the direct sign-grid method below attains the required order.

At fixed $t$, the conditional second and fourth moments of each weighted observation are $O(h^{-1})$ and $O(h^{-3})$, from $\sum_j|W_j|\le C$ and $N\max_j|W_j|\le C/h$. The martingale fourth-moment bound gives $O((Th)^{-2}+(Th)^{-3})$ for the average centered fluctuation. Evaluate signs on a software grid of spacing comparable to $r=\eta h+\eta/q+\epsilon_q+(Th)^{-1/2}$. Take the largest point with positive estimated score (defaulting to the left endpoint). A point $k$ spacings away has wrong-sign probability $O(k^{-4})$ for $k$ above a fixed threshold, by the restoring gap and fourth moment. The union bound over points farther away is $O(k^{-3})$, yielding squared error $O(r^2)$ by tail summation. Choose
$h=\min(h_0,\max(1/q,(T\eta^2)^{-1/3}))$,
with $h=h_0$ at $\eta=0$ and trivial bounded error for a finite range of smaller $q$. The $4q+1$ angle nodes fold to $2q+1$ distinct biases. This proves the stated upper bound.

For the large-$\eta$ case, do not interpolate: allocate equal deterministic doses at $\min(K,\lfloor T^{1/3}\rfloor)$ evenly spaced biases. Each model's actual sign is correct and its gap at least $\kappa|m-b|$. Batch fourth moments and the same largest-positive rule give $O(T^{-1/3}+1/K)$. Indeed the score average has fourth centered moment $O((K'/T)^2)$ with $K'\leq T^{1/3}$, and $k$ spacings away its error probability is $O(k^{-4})$.

## Lower bounds

The stable-profile submodel gives the parametric $T^{-1/2}$ lower and the exact $\exp[-C K\log(K+1)]$ floor proved in the main paper; its identical-law construction also applies to positive constant-reference profiles allowed here. For bias-dependent bounds choose a smooth compactly supported $A_0$ with slack inside each pixel. The dilation $A_r(z)=r^{-1}A_0(z/r)$ has $\|A_r-A_0\|_1\le C|r-1|$ near $r=1$ by differentiating and integrating $\left|A_0(z)+zA_0'(z)\right|$. Compare $m_1=m_0+\delta$ with $m_0$. Whenever $|b-m_0|>C_0\delta/\eta$, use $r_b=(m_0-b)/(m_1-b)$ in the alternative profile. It remains within its original pixel and within the response budget, and $e^{i(m_1-b)r_bz}=e^{i(m_0-b)z}$ makes each pixel amplitude exactly identical. Inside the band keep $A_0$ unmodified; the integrated count rates differ by $O(\delta)$ there. Baselines can stay fixed and bounded away from zero.

Any nonadaptive exposure distribution, including the mean distribution of a randomized schedule, allocates only an $O(\delta/\eta)$ fraction of its dose to this band for some central $m_0$, by averaging over $m_0$. For $\eta$ at least a constant times $T^{-1/2}$ take $\delta=c(\eta/T)^{1/3}$ sufficiently small; the total KL is $O(T\delta^3/\eta)$ and a two-point test gives the lower bound. For smaller $\eta$ the parametric submodel already suffices. And if $K$ bias values are fixed, their largest gap in the slope prior has width at least $|I|/(K+1)$. Center $m_0$ in that gap and take $\delta$ a small fixed multiple of $\eta$ times its width. Dilation works at every offered bias, giving an exact $\eta/K$ floor even with unlimited dose. The matching menu order follows by equating these floors, separately, to $R_T$.

The lower bounds require the flexibility to shift density *inside* a pixel. A known subpixel weighting, true spatially resolved quadrature, or bias choices that respond to data with no preset menu restriction changes the experiment. No inference about CAST or hardware performance is intended.
