# Physics #1: Exact two-stream classification with an uncalibrated phase network

## Model and answer

In the ideal cold-stream model, stream \(\ell=1,2\) has a single velocity \(v_\ell\) in a known bounded domain \(D\subset\mathbb R^d\), with labels supplied by the resolved spectral lines. Each line has a nonzero measured complex coherence on every selected directed edge of the sensor network. Normalize its magnitude to one. With sensor Fourier-position vectors \(q_i\) (known mass scale included), the data are
\[
 c_{ij,\ell}=\exp i\{\theta_j-\theta_i+(q_j-q_i)\cdot v_\ell\},
\]
with unknown offsets \(\theta_i\) constant across the two lines. A known laboratory boost can be removed before using the model. Instrumental dispersion that leads to distinct unknown offsets at the two lines is not included. The spatial Fourier coherence model is motivated by [Dark Matter Velocimetry with Quantum Networks](https://arxiv.org/abs/2611.15878); this note treats a separate two-atom inverse problem and does not assume a real stream observation.

**No, the correlations alone generally do not recover absolute velocities.** All aliases are classified by the edge matrix \(B\), whose rows are \(q_j-q_i\), and its wrap subgroup
\[
 \Lambda_B=\{h\in\mathbb R^d:B h\in2\pi\mathbb Z^{|E|}\}.
\]
For fixed data choose any feasible relative separation \(\Delta=v_2-v_1\). The ordered velocity pairs compatible with the data are exactly
\[
 \{(w,w+\Delta+h): h\in\Lambda_B,\ w\in D,\ w+\Delta+h\in D\}.
\]
If the lines are unlabeled, quotient by their simultaneous exchange; the theorem otherwise labels them. A common-shift ambiguity survives arbitrary static baseline diversity, including a continuum of edges, as long as the positions and node phases remain fixed and uncalibrated.

## Proof, including necessity and sufficiency

The ratio \(c_{ij,2}/c_{ij,1}\) equals \(\exp(i B_{ij}\Delta)\), so any rival separation differs by an element of \(\Lambda_B\). For any proposed feasible pair \((v'_1,v'_2)\) with that separation property, choose
\[
 \theta_i'=\theta_i+q_i\cdot(v_1-v'_1)\pmod{2\pi}.
\]
Then the first-line phases are identical on every edge. Their ratios are identical by assumption, which gives the second line. No connectivity condition is necessary. If a connected network is used, equivalently compute \(\Lambda_B\) using any spanning tree (all other baseline differences are sums along tree paths). Disconnected component offsets are additionally undetermined but do not change the velocity classification.

The sharp no-wrap condition for recovery of separation for **all** pairs in the domain is \(\Lambda_B\cap[(D-D)-(D-D)]=\{0\}\). If it fails, select the two distinct feasible separations witnessing the intersection; the gauge construction supplies identical data. For example, \(d\) independent baselines satisfying \(|b\cdot\Delta|<\pi\) for every \(\Delta\in D-D\) give a direct principal-argument inverse. Having rank \(d\) alone does not remove nonzero wraps.

When B has full column rank, Λ_B is discrete: it is a subgroup of the full-rank lattice obtained from any d independent rows. Thus for a bounded D there are only finitely many nonzero wrap differences to screen. A single new uncalibrated baseline in a generic direction and length removes those differences: for each unwanted h the bad rows are the hyperplanes b·h=2πj, j an integer. Choose b outside their union and measure both lines on that edge (the same new instrumental phase again cancels). This removes wrapping of Δ, not the common shift. Such a choice need not be well conditioned if b is near one of the hyperplanes.

## Exact additional measurements and geometry

An absolute calibrated observation means the relevant node phase differences have been independently measured, or a known-velocity pilot sharing exactly the same instrumental offsets has been observed. Subtract the pilot phase from either stream to obtain an absolute modular phase map \(w\mapsto\exp(i Cw)\) on the chosen calibrated baselines. With the original \(\Delta\) unwrapped, calibrating either line on rows \(C\) whose wrap subgroup intersects \(D-D\) only at zero determines both velocities. This is one extra reference acquisition over a spanning short-baseline set, not one scalar phase in three dimensions. In an open velocity domain fewer than \(d\) independent linear calibrated phases leave a local common-translation nullspace. For a particular data fiber, the exact necessary-and-sufficient test is injectivity of this map on that fiber's feasible first velocities.

A calibration-free method uses known motion of the geometry while the offsets remain constant. At epochs \(t\), use Fourier positions \(q_i^{(t)}\); let \(B_t\) be the corresponding edge matrix, with the same edges measured on every epoch. After removing the known laboratory boost, the time ratio at a fixed edge and line gives \(\exp(i(B_t-B_0) v_\ell)\). Stack these differences into \(C\). The exact aliases for any ordered pair are now those satisfying individually \(C(v'_\ell-v_\ell)\in2\pi\mathbb Z^{\mathrm{rows}(C)}\) and jointly \(B_0[(v'_2-v'_1)-(v_2-v_1)]\in2\pi\mathbb Z^{|E|}\). Necessity follows from the two ratio operations; sufficiency uses the gauge above with \(q_i^{(0)}\) and the time congruences. Short independent displacement differences suffice for absolute recovery. Rotation about one fixed axis alone leaves an axial shift: every row of \(B_t-B_0\) is perpendicular to the axis, and both velocities may shift along it while changing only the fixed offsets. Two ordinary scans with the same arrays and unchanged geometry do not provide an anchor.

## When line centers give kinetic speeds

Resolving labels is not the same as discarding absolute line-center information. If calibrated nonrelativistic line positions and the known rest mass give the two speeds at a known observer boost \(u\), put \(w=v_1-u\). For each feasible modular separation \(\Delta\), the remaining conditions are
\[
 |w|^2=s_1^2,\qquad 2w\cdot\Delta=s_2^2-s_1^2-|\Delta|^2,
\]
plus domain restrictions. This is an exact sphere-hyperplane description (and for \(\Delta=0\) either the sphere or empty). At a single epoch in three dimensions and nonzero \(\Delta\), an interior feasible non-tangent solution generally lies on a circle, so the extra scalars need not identify the common shift.

At a second known boost \(u+b\), a single matched line gives a further linear constraint
\(2w\cdot b=s_1^2+|b|^2-s_{1,b}^2\).
For \(b\) independent of \(\Delta\) this leaves at most two points in three dimensions, related by reflection across the plane spanned by \(b,\Delta\) in the \(w\) coordinates. Measuring the other line at the same boost supplies no new direction because its velocity is \(w+\Delta\). A third boost increment independent of that plane, or one unwrapped calibrated directional phase transverse to it, gives uniqueness for each already unwrapped separation. In all cases retain the exact domain intersections and test any modular separation branches. Confusing linewidth labels with calibrated absolute speeds, or allowing unknown frequency-dependent sensor phase, changes the identifiability question.

## Scope

Exact noiseless classification and sufficient ways to remove the ambiguities; not inference from real data, not finite-sample error or hardware feasibility, and no novelty claim for standard interferometric phase cancellation.
