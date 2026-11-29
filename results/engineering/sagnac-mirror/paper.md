# One-switch self-calibration for a scalar Sagnac readout

**Pomirleanu Vlad-Andrei**

## Abstract

We study a one-channel optical rotation readout under a constant-parameter scalar Adler equation with unknown backscatter quadratures, readout offset, and visibility. Constant bias has an exact mirror ambiguity. A single known switch from $+D$ to $-D$, chosen to force phase reversal, identifies the signed rotation and all nuisance parameters from an arbitrarily short noiseless open arc traversed in both directions. On a compact prior with positive visibility and a guaranteed reversal margin, the parameter-to-trace map is uniformly bi-Lipschitz, and a fixed finite time grid retains this stability. The noisy reconstruction theorem does not differentiate measured data.

## Model

At known times observe one scalar photodiode output $y(t)$:
$$
\dot\psi=\omega+d(t)+A\sin\psi+B\cos\psi,\qquad
y=a+b\cos\psi,\quad b>0.
$$
Here $\omega$ is the signed rotation contribution, $A,B$ are constant backscatter quadratures, $a,b$ are readout offset and visibility, and $\psi_0$ is the unknown initial phase modulo $2\pi$. The bias $d(t)$ is known. An unknown constant optical readout phase can be absorbed into the definition of $\psi$ and correspondingly rotates $A,B$, but does not alter $\omega$. This is a reduced model, not the coupled intensity and phase equations of a general laser gyroscope.

## Exact identification from one switch

At constant bias $d_0$, replacing $\psi$ by $-\psi$, $\omega$ by $-\omega-2d_0$, and $B$ by $-B$ preserves the scalar observations. Thus a single unmodulated readout does not determine the sign at zero bias.

Instead switch from $+D$ to $-D$ at a known interior time and take
$$
D>|\omega|+\sqrt{A^2+B^2}.
$$
The phase increases before the switch and decreases after it. The two segments traverse a common one-sided open phase interval. Shrink it if necessary so its interior contains no zero of $\sin\psi$; this also works when the switch occurs at an optical extremum. Output levels $y$ then index the common phase arc uniquely. Pair the two observed derivatives $v_+(y),v_-(y)$ at the same output level to obtain
$$
v_+(y)-v_-(y)=-2Db\sin\psi,\qquad
W(y):=\frac{[v_+(y)-v_-(y)]^2}{4D^2}=b^2-(y-a)^2.
$$
Therefore $W(y)+y^2=2ay+b^2-a^2$; two distinct paired levels determine $a$ and $b>0$. The unsquared difference determines signed $\sin\psi$, and the output determines $\cos\psi$. Subtracting the known $d$ from the resulting phase speed gives
$$
\frac{v_d(y)}{-b\sin\psi}-d=\omega+A\sin\psi+B\cos\psi.
$$
The functions $1,\sin,\cos$ are independent on every open arc, so $\omega,A,B$ are unique. Backwards integration determines $\psi_0$ modulo $2\pi$. No full revolution or independently calibrated gain and offset is required.

## Uniform finite-grid stability

Fix a compact prior for $\vartheta=(\omega,A,B,a,b,\psi_0)$ with a positive lower bound on $b$, a positive reversal margin, and strictly positive durations on each side of the fixed switch. Let $F(\vartheta)$ be the observation curve. We show that
$$
c\,d(\vartheta,\vartheta')\le
\|F(\vartheta)-F(\vartheta')\|_\infty
\le C\,d(\vartheta,\vartheta')
$$
for constants $c,C>0$ depending on the prior and timing, using circular distance for the phase coordinate.

To see why the differential never loses rank, suppose an infinitesimal parameter perturbation leaves the output curve unchanged to first order. On the shared arc its phase perturbation must be
$$
\delta\psi=H(\psi)
=\frac{\delta a+\delta b\cos\psi}{b\sin\psi}.
$$
Linearize the phase equation on each side. At paired phases, the linearized right-hand side is the same, while the differentiated left-hand sides differ by $2D H'(\psi)$. Thus $H$ is constant on the arc. The identity $\delta a+\delta b\cos\psi=bH\sin\psi$ forces $\delta a=\delta b=H=0$. Linearizing again gives $\delta\omega=\delta A=\delta B=0$, and then the homogeneous phase perturbation vanishes everywhere. Thus the differential is injective at every point in an open neighborhood of the prior satisfying the same strict margins.

Smooth parameter dependence on each time segment and continuity through the switch give a uniform positive lower bound for the differential on unit vectors over the compact prior. A uniform local Taylor estimate covers nearby parameter pairs. Compactness and global injectivity cover separated pairs; smooth dependence gives the upper bound. The normalized trace secants have uniformly bounded time-Lipschitz constants, by the same smoothness estimate applied to time derivatives on the two separate segments. A sufficiently fine fixed time grid therefore preserves at least $c/2$ of the lower bound. Fitting the ODE on that grid, to observations with sup error at most $\varepsilon$, gives a best fit at parameter distance at most $4\varepsilon/c$. No measured derivatives enter this stability proof or estimator.

## Scope and reproducibility

An explicit rational replay verifies the matched-derivative identities and parameter recovery. A separate numerical experiment illustrates the linear noise behavior and is not a proof of the uniform bound. Supporting Lean source addresses algebraic identities, not real-time existence, generic experimental performance, or the full stability theorem.

For actual laser dynamics see Di Virgilio et al., [Analysis of ring laser gyroscopes including laser dynamics](https://doi.org/10.1140/epjc/s10052-019-7089-5). The simplified mathematical result makes no claim about laboratory validation or publication priority.

