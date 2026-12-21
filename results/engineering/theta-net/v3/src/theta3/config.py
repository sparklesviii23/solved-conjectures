# (c) 2026 Vlad-Andrei Pomirleanu
"""One parameter shape for all observation families."""

from dataclasses import dataclass
from omega.config import Config as Base, Layout


@dataclass(frozen=True)
class TwoLevel(Layout):
    local: int = 0
    folded: bool = False

    @property
    def a(self):
        return self.p + self.local

    @property
    def slots(self):
        return self.n if self.dense else (1 if self.folded else 2) * self.a + self.k


@dataclass(frozen=True)
class Config(Base):
    width: int = 32
    node: int = 96
    pivots: int = 8
    neighbors: int = 16
    dynamic: int = 6
    triangle: int = 16
    folded_power: float = 1
    expansion: int = 2
    depth: int = 4
    bits: int = 24
    banks: int = 24
    heads: int = 4
    head_dim: int = 16
    leaf: int = 64
    local_pivots: int = 4
    tile_rows: int = 4096
    chunk: int = 4096
    site_width: int = 96
    iterations: int = 4
    spectral_rule: tuple = (0.03046950467128837, 0.8142637449605235, -0.22606456246012255, 0.04554150893913396, -0.10109563710918122, -0.035075011075215524, 0.14269600851981443, -0.43255386236745186, 0.06386306317612908, -0.3276774736283283, -0.031476694218574124, -0.28244772825036607)
    stress_gain: float = 0.125
    stress_radius: float = 0.
    stress_steps: int = 4
    stress_start: int = 192
    stress_momentum: float = .85
    stress_relaxation: float = 1
    ridge: float = 0.50
    refinement: int = 32
    local_refinement: int = 8
    detail_gate: float = 0.25
    global_gate: float = 0.00390625
    leaf_boost: float = 4
    leaf_squares: int = 6
    leaf_trace: float = 1.e-6
    leaf_gain: float = 1.6
    relief_radius: float = .25
    reference_qr: bool = True
    alpha: float = 0.006
    tether: float = 0.22
    decay: float = 0.04
    compiled: bool = True
    bond_steps: int = 7
    bond_shrink: float = 0.12
    bond_response: float = 0.28
    bond_blend: float = 0.70
    bond_rule: tuple = (-0.00019573640020098537, 0.07430808991193771, -0.02191099524497986, 0.12499336153268814, -0.012334266677498817, 0.008562447503209114, 0.058497387915849686, 0.11458735913038254, 0.012914180755615234, 0.044949568808078766, 0.18379472196102142, -0.01762610860168934, -0.030866125598549843, 0.15564101934432983, 0.12336807698011398, -0.08279655873775482)
    response_rate: float = 0.7
    response_steps: int = 14
    response_radius: float = 1.36
    metric_weight: float = 2
    bond_softening: float = 0.8
    span_steps: int = 3
    span_softening: float = 0.8
    span_ridge: float = 1.0
    span_depth: int = 4
    span_link: float = 0.4
    axis_rule: tuple = (-0.5128683141515368, 0.21541566665955503, 0.18230323809359844, 0.1320484809794198, 0.12914481851432735, 0.1552654714199121)
    radial_rule: tuple = (3.953824281692505, -1.4615870714187622, 1.9166628122329712, -1.7522022724151611, 0.47397568821907043, 0.1725473403930664, -0.22891950607299805, 0.0696806013584137, 0.30784866213798523, 0.38373756408691406, -0.40268373489379883, -0.08736608177423477, -0.6336755156517029, -0.13267740607261658, 0.1338803619146347, 1.3438729047775269, 0.14106881618499756, -0.49518826603889465, 1.471118688583374, -0.8847408294677734, -0.1535772830247879, 0.16379164159297943, 0.32028722763061523, -0.3478972911834717, -0.17754991352558136, 2.795588493347168, 1.2922331094741821, -0.01746809110045433, -0.2133425921201706)
    radial_strength: float = .35
    axis_steps: int = 4
    axis_strength: float = 1.35
    axis_length: float = 6.
    axis_expansion: float = 0.032
    covariance_power: float = 0.625
    radius_rule: int = 3
    coaxial: bool = True
    bridge: int = 2
    medium_bridge: int = 1
    bulges: bool = True
    medium_bulges: bool = False
    short_stack: int = 2
    short_shape: tuple = ()
    short_mix: float = 0.5
    medium_mix: float = 0.5
    deferred_vote: bool = False
    medium_shape: tuple = ()
    ribbon_fit: bool = True
    wide_correction: bool = True
    short_primary: float = .75
    short_diverse: float = 3.
    medium_primary: float = 1.5
    medium_diverse: float = 2.
    diverse_reg: float = 2.
    short_angle_weight: float = .25
    signed_weight: float = 0.
    signed_floor: float = .001
    signed_near: float = .001
    signed_far: float = .04
    local_raw_weight: float = 8.
    read_all: bool = True
    short_read_all: bool = False
    intensity: float = 1.5
    short_neural: float = .85
    medium_neural: float = 1.30
    short_reg: float = 2.
    medium_reg: float = .4
    local_screw_fit: bool = True
    long_stack: int = 3
    lamination: bool = True
    lam_weight: float = 4.2
    shear: float = 0.42
    kernel: tuple = (1.0, 1.0, 1.0, 1.0, 1.0, 1.0)
    shift: bool = True
    ensemble: bool = True
    orient: bool = True
    disjoint: bool = False
    parallel: float = 0.12
    square: float = 0.20
    threshold_patch: float = 0.0
    separation: int = 6
    binding: float = 3.6
    medium_binding: float = 28.
    dipoles: bool = True
    beta: float = 3.0
    short_beta: float = 5.0
    short_access: float = 2.5
    medium_access: float = 5.
    short_range: float = 10.
    medium_range: float = 4.
    flank: float = .50
    body_response: bool = True
    motion_basis: str = "chords"
    short_motion: float = .35
    medium_motion: float = .80
    motion_smoothing: float = 3.
    motion_ridge: float = .15
    relief_width: int = 3
    short_barrier: float = 0.0
    arc_weight: float = 0.
    medium_arc_weight: float = 0.
    arc_scale: float = 1.
    arc_extent: int = 4
    anchor_steps: int = 10
    arc_bond: float = 5.9
    contour_steps: int = 16
    contour_ridge: float = 0.2
    contour_drive: float = .18
    short_contraction: float = .80
    medium_contraction: float = .72
    short_anisotropy: float = 1.25
    medium_anisotropy: float = .75
    short_extension: float = .90
    medium_extension: float = .97
    contour_bond: float = 5.82
    medium_drive: float = .60
    window_period: int = 3
    window_sizes: tuple = (42,48,54)
    window_rule: str = "interior"
    short_partition: tuple = ()
    medium_partition: tuple = ()
    short_completion: tuple = (0.88, 5, 0.2, 0.4)
    medium_completion: tuple = (0.88, 5, 0.3, 0.6)
    mobile: float = 0.45
    collective: float = 1.25
    compliance: float = 0.08
    closure: float = .72
    short_closure: float = .74
    closure_ridge: float = .025
    clearance_rate: float = 0.
    clearance_radius: float = 4.8
    angle_weight: float = 0.01
    hand_weight: float = 0.0
    raw_weight: float = 0.18
    barrier: float = 0.75
    clearance: float = 8.5
    support_slope: float = 0.4
    cooperative: bool = True
    faces: bool = True
    cavity: bool = True
    screw: bool = True

    def layout(self, n):
        if n < 4:
            raise ValueError("Too few vertices")
        if n <= self.threshold:
            return TwoLevel(n, n, 0, True)
        g, l = self.pivots, self.local_pivots
        if g not in (6, 8) or l not in (0, 4) or self.leaf != 64:
            raise ValueError("Invalid pivot layout")
        if n > 512:
            return TwoLevel(n, g, 16 - g - l, False, l, True)
        k = min(self.neighbors, 36 - 2 * (g + l))
        return TwoLevel(n, g, k, False, l)

    @property
    def threshold(self):
        return 80


LENGTH = {"A": 1.5, "D": 3.0, "R1": 5.9, "R2": 1.4}
