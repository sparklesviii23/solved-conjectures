# Strict projective simulability at the requested visibility

Let F be the exact twirled projective simulation from the archived Cayley seed, and let e bound the maximum operator norm of its nine SIC-effect errors relative to H(v_b), where v_b=78233/100000. The adjacent verifier encloses all three eigenvalues of each error using the rational S,L and the quadratic-field T of the seed.

For any Hermitian perturbations D_i on the nine labeled SIC effects, put D_f=-ΣD_i. Write λ=v/v_b and R_i=[λ(H_i(v_b)-F_i)+D_i]/(1-λ). The script verifies λe+ρ < (1-λ)r for r=27/1000. Thus every choice with max_i ||D_i||≤ρ has ||R_i||<r. With weight 2r for each i, realize the binary effects (I±R_i/r)/2 on i and f by spectral measurement and stochastic labeling. Add deterministic outcomes with weights 1/12-r per SIC and 1/4-9r for the flag. This normalized mixture realizes H(0)+R. Mixing it with F in proportions 1-λ and λ gives H(v)+D.

At v=3911649/5000000 the certified ρ is 1/1000000000. At v=78232983/100000000 the verifier checks the same construction with ρ=0. At the former visibility, choose D_i=ρ sign(W_i-W_f), using zero on the kernel. The resulting projective simulation proves

    M_PVM(W) ≥ <W,H(v)> + ρ Σ_i ||W_i-W_f||_1.

Only common-matrix witnesses can attain equality with the unperturbed Hesse score. If Hesse is Helstrom-optimal at W, this also strictly bounds the optimized gap below zero for every non-gauge W. Continuity gives a neighborhood of each such W with negative gap.

Duplicating witness labels leaves both support values invariant at the duplicated tuple. Merging the corresponding effects of any labeled PVM or POVM recovers an admissible measurement for the original witness, and assigning everything to a single copy gives the reverse inequality. Thus duplication preserves this strict gap, including when optimizing over all POVMs. The argument only transfers a gap at a witness where the original Hesse POVM maximizes the noisy score.

These results concern the specified rational visibility. Support maximizers at the actual Hesse threshold and universal simulability require separate arguments.
