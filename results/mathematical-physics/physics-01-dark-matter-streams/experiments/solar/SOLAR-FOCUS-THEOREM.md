# One-line mass identifiability with Newtonian solar focusing

This is a theorem for an idealized inverse model, not an instrumental result. The point-Sun model, tracked branch, circular Earth orbit, common geocentric evaluation of the stream at both sites (no site-dependent solar-gradient or Earth-gravity effects), known rotations, and continuous noiseless data are essential to the stated scope.

## Forward model and demodulation

Let `e(theta)=(cos theta,sin theta,0)` be the position unit vector on a radius-R circular Earth orbit, and `o(theta)=O J e(theta)` the orbital velocity, with `O=sqrt(GM/R)>0` and J the rotation by +90 degrees in the ecliptic. Write the asymptotic stream velocity as `u=V h`, with V positive and h a unit vector. The point-mass solution is

    v_h,V(theta) = V h + V/2 (1 - s sqrt(1 + A/q(theta))) (e(theta)-h),
    q(theta) = 1 - h dot e(theta),         A = 4 GM/(R V^2),

where `s=+1` is the direct branch and `s=-1` the secondary branch. This is Eq. (7) and Eq. (9) of [Ling, Sikivie and Wick](https://arxiv.org/html/astro-ph/0405231#S2): their `a=GM/V²` and `sin²(theta_sep/2)=(1-h dot e)/2` give exactly A/q. For a point Sun both branches exist; modelling a finite solar interior is separate. The replay independently checks the energy identity `|v|²=V²+2GM/R`.

Let `P` be orthogonal projection into the plane perpendicular to Earth's spin axis. For two sites with nonzero difference in rotational velocity, their rotation difference sweeps that plane:

    r_A - r_B = a cos psi + b sin psi,

where a and b are linearly independent known vectors in that plane, and psi is the sidereal phase. The difference of their two line centres, multiplied by c², is

    m (o - v_h,V) dot (a cos psi + b sin psi)
        + m/2 (|r_A|² - |r_B|²) + differential calibration.

m denotes rest frequency; particle mass is proportional to it. Shared arbitrary additive drift cancels first. Each site's squared rotational speed is constant and can be absorbed in a differential offset.

For a dense set of spin and orbit phases, Fourier coefficients at harmonic 1 in psi extract `P[m (o-v_h,V)]` up to the corresponding nuisance envelope. For time-series data observed exactly on any open interval in the analytic model, equality extends to all real times by analyticity. Any difference of polynomial differential baselines must then be constant because all other terms are bounded. If the spin/orbit phase rates are incommensurate, the resulting time orbit is dense on the two-torus, yielding the same extraction. Alternatively, a rational rate relation with at least three distinct spin phases for every fixed orbit phase also suffices when drift has only spin orders 0 and 1, since three such observations separate the constant and the two quadratures. No such conclusion is claimed for fixed sidereal phase or arbitrary finite cadence. A pure sidereal differential drift adds only a constant to the two-component envelope. A general nuisance `Re[(finite trigonometric polynomial in theta) exp(i psi)]` adds only a finite trigonometric polynomial vector to it, hence is entire as a function of complex theta.

## Global result

Assume the spin axis is not in the ecliptic plane (so P is injective on that plane).

**Theorem.** Fix a tracked branch. If both candidate incoming streams are off the ecliptic plane, the mass is globally identifiable from this ideal data with arbitrary polynomial differential baseline and pure-sidereal differential terms. For the subset of streams that are neither polar nor in the ecliptic, identifiability holds even allowing arbitrary differential first-spin-harmonic nuisance with any fixed finite orbital Fourier orders. A polar input remains distinguishable from a nonpolar one under these nuisance assumptions, but the polar mass becomes unidentifiable if both fundamental mixed sidebands are free.

**Proof for a nonpolar, off-ecliptic input.** Define `h_xy=H(cos phi,sin phi)`, with 0<H<1. Then the complex zeros of q and q+A are respectively

    theta = phi +/- i arcosh(1/H)       mod 2 pi,
    theta = phi +/- i arcosh((1+A)/H)   mod 2 pi.

All these zeros are simple. The former yield inverse-square-root singularities of the focused envelope and the latter square-root branch points. Neither type is removed by P: at any listed theta, the imaginary part of `e(theta)-h` is a nonzero real vector in the ecliptic plane. Therefore the complex projected coefficient does not vanish. Polynomial nuisance envelopes have no finite branch points and cannot remove either kind. If envelopes agree for all real theta, the analytic germs agree under continuation on any common branch domain: near any unmatched point one could continue on a slit disk and obtain a nonzero half-power expansion on just one side, impossible. Hence the two sets of points, including their kinds, agree. The first set fixes H and phi, and the second fixes positive A and hence V. At a zero of q, the coefficient of `q^(-1/2)` is a common nonzero real scale times `m P(e(theta)-h)` (the square root of A is shared and the branch can be approached from real theta at fixed real part phi). Its imaginary part is the common nonzero vector `P Im(e(theta))` times that scale times m. Therefore masses agree, even across opposite possibilities for h_z. If a different fixed branch is proposed in the second model, same comparison exchanges the coefficient's sign, incompatible with positive masses.

**Proof for a polar input.** Here q=1 and the only angular terms in `m P(o-v)` are `m P(O J e - B e)`, where real `B=V(1-s sqrt(1+A))/2`. A nonpolar input cannot match: it has genuine branch points where this envelope is entire. Against another polar input, after equal constant terms are removed, injectivity of P on the ecliptic gives `m(O J e-B e)=m'(O J e-B' e)`. Taking the dot product with J e gives m=m'. An unrestricted nuisance spanning both fundamental mixed sidebands can instead absorb these first annual quadratures exactly. Inputs exactly in the ecliptic pass through the point caustic and are excluded from the theorem.

Analytic identifiability does not guarantee stable estimation, especially if the first few harmonics are projected away or the source is close to polar. Finite cadence and noise require separate tests. The proof uses the circular orbit; real eccentricity is not incorporated in this theorem. If `v(t)` is arbitrary rather than point-Sun focusing, the known exact alias `m' (o-v') = m(o-v)` is restored by taking `v'=o-(m/m')(o-v)`; adding more fixed sites does not help against that alias.

## Synthetic check

Run `OPENBLAS_NUM_THREADS=1 python solar_focus.py` with NumPy and SciPy. The replay tracks the direct branch with two sites at latitudes +45 degrees separated by 180 degrees in longitude, 360 paired readings at varied sidereal phase, 100 MHz nominal rest frequency, independent Gaussian centre error of 1 mHz per site per epoch, and projected offsets, linear trend and unknown pure sidereal quadratures. The local asymptotic error profiles out three unknown stream-velocity directions. The 300 Monte Carlo replicates start at the truth (local basin study), not a blind global fit. In the wrong-mass columns, both signs of h_z are searched numerically with differential evolution over a bounded box and |u_z| >= 1 km/s; these are optimizer residuals, not certified minima. Model, cadence and line-estimation assumptions need experimental validation.

## Addendum: elliptical Kepler orbit, including fixed finite Fourier calibration terms

The circular-orbit theorem extends to eccentricity `0<ec<1`, including all incoming directions off the ecliptic, even with a fixed finite set of arbitrary differential mixed sidebands at (spin frequency + integer × mean orbital frequency). Here `e(theta)` is still the radial unit vector, not eccentricity. Let `x=(1,0,0)` point to perihelion, `p_orb` be the orbital semilatus rectum, `O=sqrt(GM/p_orb)`, and `theta` be true anomaly. The focal solution above uses

    r = p_orb / g(theta),       g(theta)=1 + ec cos theta,
    o = O J(e(theta)+ec x),    A(theta)=A0 g(theta),  A0=4GM/(p_orb V²).

First extract the envelope by two-phase demodulation in real mean anomaly M, as before, and only then reparameterize it by the real true anomaly theta. This does not presume a global inverse of complex Kepler's equation. When used, the finite calibration Fourier modes are analytic in complex theta away from the zeros of g: via eccentric anomaly E, the standard real identity is

    cos E=(ec+cos theta)/g,    sin E=sqrt(1-ec²) sin theta/g,
    exp(ik M)=(cos E+i sin E)^k exp(-ik ec sin E),   k integer.

The right side supplies the complex continuation. The rational factor is nonzero wherever g is nonzero because `(cos E+i sin E)(cos E-i sin E)=1`.

Classify the possible envelopes by their finite branch points away from `g=0`:

1. **Nonpolar and nonexceptional:** `0<H<1` and `h_xy ≠ -ec x`. The two simple zeros of q have the same location formulas as in the circular proof, and are disjoint from the zeros of g. Indeed q zeros have real part phi and imaginary height arcosh(1/H), while g zeros have real part pi and height arcosh(1/ec). Thus at a q-zero the genuine inverse-square-root term has leading coefficient proportional to `m V sqrt(A0 g(theta)) P(e(theta)-h)`. Its magnitude is nonzero and neither the q+A square-root terms of other models nor the nuisance modes can hide it. Equality determines H,phi. Both candidate models then have the same q and g and the common factor `V sqrt(A0)=2 sqrt(GM/p_orb)` does **not** depend on V. After dividing by the common nonzero scale (with the sign fixed by continuation, or comparing absolute magnitudes), imaginary parts of this coefficient fix m. This route does not need the second pair of branch points or a separate estimate of incoming speed. In particular q+A roots can contribute only nonnegative half powers at any nonzero q.
2. **Polar:** q=1. The focused envelope has genuine square-root branch points, but no inverse-square-root ones; they are at `cos theta=-(1+A0)/(ec A0)`, disjoint from `g=0`. The coefficient survives projection by the same imaginary-part argument. The locations fix A0, hence V. The imaginary parts of the local leading coefficient then fix m. Calibration is analytic at those points.
3. **Exceptional nonpolar:** `h_xy=-ec x`. Here q=g and A/q=A0 is constant, so the astronomic envelope is entire in theta. This makes it distinguishable from the other two cases by their branch points away from g=0. To compare two exceptional inputs, their astronomical envelope difference is entire and contains only first true-anomaly harmonics and a constant. With pure-sidereal calibration nuisance alone, the difference of those first true-anomaly harmonics must vanish. With finite mean-anomaly Fourier nuisance, the same is true: at either simple complex zero of g, `sin E` has a simple pole with nonzero residue. In any scalar nonconstant Laurent polynomial of `exp(iM(theta))`, the term with largest positive k dominates exponentially along a ray where `Re(-i ec sin E)` tends to positive infinity; if only nonpositive k are present, the most negative one dominates along the opposite ray. The meromorphic prefactors have at most polynomial growth or decay and cannot prevent unbounded exponential growth. Thus no nonconstant such polynomial is entire. Apply componentwise to the difference of the calibration envelopes. Once their constant difference is removed, equality and injective P reduce to `m(O J e - B e)=m'(O J e-B' e)`. The dot product with J e gives m=m'.

This analytic separation does not supply a uniform precision bound. In particular the new polar distinction can become arbitrarily weak as eccentricity tends to zero under free sideband fits. Exact mass identification in the stated model is different from accurate inference at instrument noise levels. The replay also runs the same synthetic exercise at `ec=0.0167` via `python solar_focus.py --eccentric`.
