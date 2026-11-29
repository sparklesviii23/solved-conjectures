# Physics #12: no uniform off-grid bound for the bare finite-clock work readout

## The question and the observable

Cepollaro et al., “Autonomization of Quantum Systems and the Emergence of the Work Operator” (https://arxiv.org/abs/2607.20602), Appendix A.2(b), construct a finite cyclic step U_d from exact time-ordered system propagators. A self-adjoint logarithm generates an autonomous V(t) satisfying V(Δ)=U_d for Δ=τ/d. This yields exact grid-time **system dynamics**. That result by itself does not identify the work law for a specific freely chosen finite-clock energy. Here fix the natural calibration: the bare clock energy H_C is the same logarithm convention applied to the empty shift S, and the readout is the spectral law of W_aut(t)=H_C−V(t)†H_C V(t) in the prepared system and clock, as motivated by Eq. (13). This is not a two-projective-energy-measurement protocol. The ideal law is the spectral law of U(t,0)†H_S(t)U(t,0)−H_S(0) on the initial system.

Two exact counterexamples follow. One uses the principal logarithm and a fixed smooth periodic drive; the other achieves zero work error at every tick and still fails off-grid for an allowed nonprincipal logarithm. All ideal and autonomous observables and time dependences are specified explicitly. They disprove a uniform vanishing 1-Wasserstein error for these constructions, not all possible finite clock designs or readouts.

## 1. Principal-log counterexample with a fixed smooth drive

Set Ω=2π/τ. Use odd d≥5 and choose Fourier indices k=−(d−1)/2,…,(d−1)/2, with ⟨j|k⟩=exp(2πijk/d)/√d. The shift S|j⟩=|j+1⟩ has eigenphase exp(−2πik/d), so H_C|k⟩=Ωk|k⟩ is its principal logarithm divided by −iΔ. The clock starts at |0⟩ in the tick basis (uniform in the Fourier basis). The system is scalar, or any finite-dimensional system with this scalar drive times identity:
 
    H_S(t)=η Ω cos(Ωt) I, with η=1/32.

To avoid an overall scalar-energy convention entirely, take the same formula with I replaced by σ_z in a two-level system prepared in its +1 state. Both dynamics and work readouts are block diagonal in σ_z, so their laws in that state equal the scalar calculation below; the two-level energy splitting genuinely varies. The integrated phase on the chosen sector is η sin(Ωt). In clock tick coordinates put F=diag(sin(2πj/d)), G=exp(−iηF). Every step, including wrap-around, then gives U_d=G S G†, because the integrated drive over one period is zero. The principal H_tot equals G H_C G† by unitary conjugacy and V(t)=G exp(−itH_C)G†. Since G|0⟩=|0⟩, writing B=G†H_C G and S_t=exp(−itH_C), the mean autonomous work is ⟨0|(B−S_t†B S_t)|0⟩. The ideal law is the point mass at ηΩ(cos(Ωt)−1).

Define C=i[F,H_C]. In Fourier coordinates, F_{kl}=(δ_{k,l+1}−δ_{k,l−1})/(2i), with congruence of subscripts modulo d. Each ordinary adjacent pair contributes two entries of C of value −Ω/2. The adjacent pair wrapping from one Fourier end to the other has two entries of value +Ω(d−1)/2. Hence the first-order mean is

    η Ω (d−1)/d [cos(Ωt)−cos((d−1)Ωt)].

This term vanishes at the tick times. At the half tick t*=Δ/2 it instead equals 2ηΩ (d−1)/d cos(π/d), at least ηΩ for odd d≥5. Importantly, the estimate below controls all higher orders uniformly in d.

Let |X|Σ be the sum of absolute matrix entries in Fourier coordinates. F has maximum absolute row and column sums equal to one, giving |[F,X]|Σ≤2|X|Σ. Also |C|Σ/d≤2Ω. Expanding conjugation in iterated commutators gives

    |B−H_C−ηC|Σ/d ≤ (|C|Σ/d) ∑_{m≥2} 2^{m−1}η^m/m!
                    ≤ 2Ω η² exp(2η).

Both mean terms individually use a vector with every modulus 1/√d, so the total mean remainder is bounded by 4Ωη² exp(2η)≤ηΩ/2 for η=1/32. Therefore the autonomous mean at t* is at least ηΩ/2, while the ideal work at that time is nonpositive. The difference of means lower-bounds 1-Wasserstein distance, so

    sup_(0≤t≤τ) W₁(law W_aut(t), law W_ideal(t)) ≥ Ω/64

for every odd d≥5. Consequently, no bound tending uniformly to zero in d is valid for this principal-log bare-energy model, even for a fixed analytic drive whose chosen initial system state has no dynamics error. The source's exact grid-time statement about the system state does not assert a grid-time equivalence of this finite bare-energy spectral law, and none is needed here.

## 2. Exact work laws on every tick with a nonprincipal logarithm

Now take constant qubit H_S=diag(0,Ω); the ideal work operator is zero at all times. Choose the free clock convention H_C|k⟩=Ωk|k⟩ for k=0,…,d−1 (or shift this contiguous interval without changing the argument). Then U_d=e^(−iΔ H_S)⊗S. Each eigenphase exp(−2πik/d) has a two-dimensional eigenspace spanned by |0_S,k⟩ and |1_S,k−1 (mod d)⟩. In each eigenspace take the symmetric and antisymmetric vectors as eigenvectors of H_tot, with respective eigenvalues Ωk and Ωk+2π/Δ. This is an allowed Hermitian logarithm because the full-tick unitary agrees in both vectors.

At every tick, V(jΔ)=U_d^j commutes with I⊗H_C, so the work law is exactly δ₀, in agreement with the ideal. At t*=Δ/2 the two eigenphases within each eigenspace are opposite, so V(t*) swaps the two basis vectors up to a common phase. From the prepared |0_S⟩ and tick-state |0_C⟩, the spectral work law at t* consequently has atom +Ω with mass (d−1)/d and atom −Ω(d−1) with mass 1/d. Its W₁ distance to δ₀ is exactly 2Ω(d−1)/d, approaching 2Ω. This is an exact on-grid/off-grid separation with a single, constant, d-independent target Hamiltonian. The logarithm branches, not the target, do the work of producing it.

## Interpretation

Nearest-tick agreement is not a bound between ticks. In the principal example the mismatch comes from coupling two Fourier neighbors across the spectral cut, whose bare energies are separated by order d even though their phase separation is one grid step. Repair options such as smoothing the clock preparation, altering the branch or preparation, or changing the operational readout require separate assumptions and are not excluded by these examples.

The included replay checks the first-order identity, uniform remainder, and branch counterexample against finite matrices. It is a diagnostic; the inequalities and counterexamples above are analytic.
