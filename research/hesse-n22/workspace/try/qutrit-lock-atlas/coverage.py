"""Numbered crosswalk between the 50 requested observable groups and scalar fields."""
from atlas_io import DATA,dump

GROUPS = """
inradius_K
vol8_K gram_det_XtX
kappa_K rank_X
gram_eig_min gram_eig_max
gram_rank_eff gram_spectral_entropy
cone_weight_min cone_weight_max
frame_potential_E frame_potential_unweighted_excess
polar_body_radius
dist_to_hesse_proj dist_to_phased_sic
reducible_defect
x_min x_max x_std
num_near_collisions num_near_collisions_097
ramsey_red_edges
ramsey_blue_triangles
ramsey_red_k4_count ramsey_red_omega
min_triple_max_amp
bargmann_abs_mean bargmann_abs_std
bargmann_phase_coherence bargmann_near_real_fraction
triple_det_min triple_det_max triple_det_zeros
gurvits_Z1 gurvits_Z2 gurvits_H1
v_true
v_leakage_unrestricted
v_polar84_intended
v_polar84_relabel
v_120_polar_pair_relabel
v_120_zero_bias
v_clock84_relabel
v_pair36_relabel
v_gurvits_D1 v_gurvits_D1_matrix
v_best_3subset v_best_4subset v_bloch_antipodal
active_support_k_opt k_min_at_075
mass_entropy_t t_min t_max corr_t_c
s_bar_min s_bar_mean s_bar_max
bias_norm_min bias_norm_mean bias_norm_max bias_ratio_mean
tight_label_count
opt_basis_count
opt_basis_pattern_3_2_1
opt_basis_tilt_to_polar tilt_to_clock tilt_to_pair
cooccurrence_density cooccurrence_gap cooccurrence_triangles
zero_bias_gap
dual_m_min dual_s_max dual_max_adj_ratio
dual_aniso_min dual_aniso_mean dual_aniso_max
dual_rank1_count
dual_bias_cosine
dual_neighbor_cosine
dual_gram_rank_eff dual_gram_cond
binary_max_surplus
local_grad_norm local_fd_directional
n8_global_min_report
geodesic_transitions
""".strip().splitlines()

def write(rows):
    assert len(GROUPS)==50
    scopes={"corpus":[r for r in rows if not r.get("path")],"geodesics":[r for r in rows if r.get("path")]}
    groups={}
    for i,group in enumerate(GROUPS,1):
        groups[i]={key:{scope:sum(r.get(key) is not None for r in sample) for scope,sample in scopes.items()}
                   for key in group.split()}
    dump(DATA/"coverage_50.json",dict(scope_rows={s:len(r) for s,r in scopes.items()},groups=groups,
        missing_conventions={
        "kappa_K/polar_body_radius":"Unbounded in the ambient space for rank-deficient hulls.",
        "gurvits":"Nine-label partition law required and normalization must be positive for entropy/visibility. Full matrix matching also requires equal weights.",
        "corr_t_c":"Undefined if either argument has zero variance.",
        "cosines":"Directions below the solver norm tolerance supply no meaningful cosine.",
        "dual_gram_cond":"Unbounded for singular Gram matrices; see dual_gram_is_singular.",
        "n8_global_min_report":"Run-level object linked from eight-label rows.",
        "geodesic_transitions":"Path-level object linked from path rows.",
        "visibility":"Consult both endpoints and library size on any unresolved or empty-library rung.",
        "ONBs":"A count or tilt requires a successfully reconstructed optimizer decomposition. Tilt also needs at least one basis in that library."
        }))
