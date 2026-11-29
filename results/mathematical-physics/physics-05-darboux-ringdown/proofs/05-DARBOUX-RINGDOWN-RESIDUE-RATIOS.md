# Problem 5: exact two-detector residue classification for Darboux ringdown

## Model and theorem

Let W be a real C¹ superpotential, E₀ a real factorization energy, and
  H_−=−∂²+W²−W′+E₀,   H_+=−∂²+W²+W′+E₀,   D=∂+W.
Use the same real coordinate x, wave field normalization, calibrated complex detector responses, and the time convention e^(−iωt). Suppose the outgoing Green kernels are meromorphic near a shared simple pole ω, the outgoing spaces at the pole are one-dimensional, and ω²≠E₀. For sufficient concrete conditions one can take free constant-exterior W, distinct from exceptional frequencies as below. Let ψ be a nonzero outgoing mode of H_− there and φ=Dψ the corresponding outgoing mode of H_+ (intertwining and outgoing boundary compatibility are assumed or verified below). Fix a common compactly supported source, e.g. the point impulse δ(t)δ(x−x_s), with x_s at neither mode's node. Detectors x₁,x₂ are distinct and at neither mode's node.

**Classification.** The full complex two-detector residue ratios distinguish the pair at this pole exactly when
   ψ′(x₁)/ψ(x₁)+W(x₁) ≠ ψ′(x₂)/ψ(x₂)+W(x₂).
Each individual pole has its own completely unknown complex excitation, independently in either candidate model, but it must be the same for both detectors in that model and at that pole. More generally the models are indistinguishable on a collection of visible poles exactly when equality holds at every one. Pole frequencies themselves need not distinguish anything in this setup. This is an identification test between a specified pair, not reconstruction of a general potential.

## Proof and source qualifications

Factor H_−=D*D+E₀ and H_+=DD*+E₀ with formal D*=−∂+W. Then H_+D=DH_−, and Dψ cannot vanish identically unless ω²=E₀. Given outgoing Jost solutions f_−,f_+ of a problem, its Green kernel is (up to an irrelevant overall sign convention) f_−(x_<)f_+(x_>)/Wr(f_−,f_+). At a simple Wronskian zero the Jost solutions are nontrivial multiples of the same mode, so the residue has rank-one kernel Cψ(x)ψ(y), C≠0. This uses a complex bilinear product, not a Hermitian one. The identical point impulse probes the kernel at y=x_s. Consequently the residue vectors in the two models are A_−(ψ(x₁),ψ(x₂)) and A_+(φ(x₁),φ(x₂)), with nonzero model-dependent unknown scalars. Their projective coordinates match iff the 2×2 determinant is zero, equivalently iff F_ω(x₁)=F_ω(x₂) for F_ω=φ/ψ. Nothing requires the source overlaps or Wronskian derivatives to be the same between the potentials, and no Darboux transform is applied to the physical source. For a finite or countable list of simple poles, a single x_s can avoid all relevant nodes: any nontrivial ODE mode has isolated zeros (a zero accumulation would force ψ=ψ′=0 there), so the excluded union is countable. For an extended source the corresponding nonzero condition is mode overlap, not just support disjointness from nodes.

If a source is dark at one pole, no nonzero ratio can be formed there. If only one candidate has a dark pole under a guaranteed nonzero calibrated forcing and darkness itself is observed, that is separate information; arbitrary unknown amplitudes allowed to vanish do not supply it. If a sensor is a node, the projective vector can still be discussed if its other component is nonzero, but the ordinary quotient requires the stated exclusions. Thresholds, factorization poles, higher-order/Jordan poles, and detectors measuring different differential observables are not covered by this scalar ratio theorem.

## Geometry of blind sensor pairs

Set E=ω². Off nodes F obeys
   F′=E₀−E+2WF−F².
Hence F cannot be constant on any interval on which W is nonconstant: if the constant is C, then C≠0 because E≠E₀, and the Riccati equation would force W constant. For a nontrivial smooth W this yields distinguishing nearby detectors. For real-analytic W nonconstant on a connected domain, each fixed admissible x₁ has a discrete set of blind x₂ there, since φ(x)ψ(x₁)−φ(x₁)ψ(x) is analytic and nonidentically zero. This is stronger than a genericity claim but does not say all distinct interior pairs distinguish.

**Exact free-exterior classification.** Suppose both potentials vanish outside a bounded interval and W is constant there, taking values w_L,w_R with w_L²=w_R²=−E₀. Exterior outgoing logarithmic slopes are −iω on the left and +iω on the right. Thus:
- two sensors on the same free exterior are always blind, at every pole accessible to this ratio, however far apart;
- opposite exterior sensors are never blind at a common nonzero, non-factorization simple pole: equality would require w_L−w_R=2iω. If w_L=w_R this is ω=0. Otherwise w_L=−w_R and it gives ω²=−w_L²=E₀.
For these free tails, Jost normalization of Df_± divides by the corresponding nonzero factor w_L−iω or w_R+iω. Acting with D on (ψ,ψ′)^T uses the 2×2 matrix with rows (W,1) and (W²+E₀−E,W), of determinant E−E₀. Thus Wr(Df_−,Df_+)=(E−E₀)Wr(f_−,f_+), and the normalization factors preserve pole location and simplicity away from the exceptions. The same Wronskian argument applies whenever asymptotic outgoing normalization is analytic and compatible with D. The free-exterior conclusions are exact, not claims that an exponential tail is already free.

**Calibration matters.** For opposite exterior detectors the multiplicative change of the complex ratio is G(ω)=(w_L−iω)/(w_R+iω), with the left detector in the numerator. If absolute relative complex sensor gain is unknown but constant across poles, one pole cannot separate arbitrary gains. Across two visible poles, compare ratios-of-ratios: if w_L=w_R≠0, G is injective and any distinct two poles distinguish; if w_L=−w_R, G≡−1 and no number of such exterior poles breaks the gain alias. That latter case also cannot be distinguished by magnitude-only ratios even with known gain. No robustness to low signal, pole overlap, or background is asserted.

## Explicit damped spectral example (no claim of a stable global black-hole model)

Take W=−tanh(x)/3, E₀=−1/9. Then V_−=(2/9)sech²x and V_+=−(4/9)sech²x. At ω=−2i/3 there is a shared simple outgoing pole with
  ψ=cosh(x)^(2/3),   φ=(tanh(x)/3)ψ.
Direct differentiation verifies both mode equations. The asymptotic outgoing behavior is e^(2|x|/3) for ψ at this damped pole, with the partner's tail coefficients nonzero. To verify simplicity rather than only leading outgoing behavior, set y=(1+tanh x)/2 and left outgoing solution [y(1−y)]^(−iω/2) · ₂F₁(1/3−iω,2/3−iω;1−iω;y). Gauss's connection formula gives the incoming coefficient at the right as
  Γ(1−iω)Γ(−iω)/[Γ(1/3−iω)Γ(2/3−iω)].
At ω=−2i/3 only the reciprocal Gamma of the last argument vanishes, with simple zero; the frequency is nonzero and all other Gamma arguments are finite and non-polar. The incoming coefficient is proportional to the outgoing-Jost Wronskian by a nonzero analytic factor. The nonzero Darboux normalization factors then give the shared simple pole. Here F=tanh(x)/3 is strictly increasing, so every distinct admissible pair distinguishes; x=0 is a partner node. For instance choose the same point impulse at x_s=1 and sensors x₁=2,x₂=3. The attractive partner has an additional bound state at the excluded factorization energy, so this is a spectral test at one damped pole, not a statement that its total time signal decays.

## Literature scope

- [Glampedakis, Johnson and Kennefick, Darboux transformation in black-hole perturbation theory](https://arxiv.org/abs/1702.06459) already gives the standard intertwiner, its connection to axial/polar Schwarzschild master equations, and familiar isospectral/scattering facts. Those ingredients are not new.
- [Hui, Kabat and Wong, quasinormal modes, echoes and Green's function](https://arxiv.org/html/1909.10382), §3, gives the outgoing Jost-product/Wronskian Green construction and its pole interpretation.
- [Silva et al., quasinormal modes and their excitation beyond general relativity](https://arxiv.org/abs/2404.11110), Appendix B, already discusses unequal Regge–Wheeler and Zerilli excitation factors and their Chandrasekhar relation; this is not the same observable as a calibrated finite-position ratio eliminating independent unknown source amplitudes.
- [Ferrari and Mashhoon, New approach to the quasinormal modes of a black hole](https://doi.org/10.1103/PhysRevD.30.295) gives the Pöschl–Teller spectral machinery. The example here is an application.
A targeted search for Darboux finite-position residue ratios and detector degeneracies did not locate this exact projective statement. The proof is a short corollary of classical ingredients; no priority or major-new-discovery claim. In particular it is not an inference from measured gravitational-wave ringdown, where far-zone detector operators, angular projections, and physical calibration must be modeled separately.

Replay: python physics25-new/verify_05_darboux_ringdown.py
