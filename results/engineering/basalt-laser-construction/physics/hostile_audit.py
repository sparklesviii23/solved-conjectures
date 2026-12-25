"""HOSTILE ADVERSARIAL AUDIT: Deliberately Attacking All 4 Laser-Mountain-House Breakthroughs.

Goal: Try as hard as possible to BREAK every single claim in Breakthroughs 1-4 and the CAD head,
quantifying exact physical kill-thresholds, separating what SURVIVES from what BREAKS, and
issuing mandatory design constraints.

Attacks executed:
  Attack 1 (Breakthrough #1): Optics survival in quarry dust + beam quality M^2 vs kerf depth.
  Attack 2 (Breakthrough #2):
    - Kill naive "3 mm kerf through 1 m block" via Theorem 2B (M^2=25 -> clips at 27.5 cm!).
    - Test spallation vs accidental melting window: high irradiance (>30 kW/cm^2) melts a glassy
      crust instead of spalling flakes -> must scan/wobble at 3-15 kW/cm^2!
    - Test lithostatic overburden clamping: at depth H_rock below a mountain roof, compressive
      stress sigma_v = rho*g*H clamps the kerf closed and adds directly to hydraulic wedge force!
  Attack 3 (Breakthrough #3):
    - Final cooldown cracking of a finished 30 m^3 wall from T_g = 680 C to 20 C!
    - Vesiculation / outgassing bubbles (Fe2O3 -> Fe3O4 + O2 above 1350 C + adsorbed H2O).
    - Structural tensile / seismic failure: unreinforced petrurgic basalt has high compressive
      strength (200-300 MPa) but LOW tensile strength (~14 MPa) and ZERO ductility -> REQUIRES
      embedded basalt-fiber rebar or compressive dome/arch geometry!
  Attack 4 (Breakthrough #4):
    - Kirchhoff roughness collapse (Theorem 4B): rough spalled basalt (sigma_h = 300 um) yields
      exp(-122) ~ 0 at 1.27 THz -> KILLS BNA THz on rough spalled quarry cuts!
    - Hot-rock opacity (>500 C): penetration drops from 14 mm to <2 mm -> BNA MUST scan cold/warm
      zones (<300 C), NEVER inside the melt pool!
    - Depth horizon honesty: even on smooth printed basalt, BNA sees 3-14 mm (surface layer NDT),
      NOT 1-meter deep cliff faults (those need 1-3 GHz GPR or ultrasonic arrays!).
  Attack 5 (CAD Mechanical Head):
    - Check head mass vs 520 kN hydraulic reaction force (53 tons!! A robot arm CANNOT react 53 tons
      of wedge reaction force -> wedge MUST be SELF-REACTING opposed twin-feather splitter inside
      the slot so net external reaction force on the robot wrist = ~0 kN!!).
"""
import json
import math
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent


def attack_1_optics_and_m2():
    """Attack B1: Can 100 kW Yb:YAG / fiber optics survive dust, and what happens to M^2?"""
    # A single 10 um basalt dust speck on a 100 kW window (50 mm beam -> I = 5.1 kW/cm^2)
    # absorbs P_speck ~ 0.85 * 5.1e7 * pi*(5e-6)^2 = 3.4 mW -> heats a 10 um basalt grain (mass 1.5 ng)
    # at dT/dt = 3.4e-3 / (1.5e-12 * 840) = 2.7e6 K/s -> reaches 2000 C in < 1 ms -> cracks fused silica!
    I_win_W_m2 = 100e3 / (math.pi * (0.025 ** 2))
    r_speck = 5e-6
    m_speck = (4.0 / 3.0) * math.pi * (r_speck ** 3) * 2900.0
    P_abs = 0.85 * I_win_W_m2 * math.pi * (r_speck ** 2)
    t_burn_ms = (m_speck * 840.0 * 2000.0 / P_abs) * 1e3
    return dict(
        attack="Dust thermal runaway on 100 kW protective window",
        window_irradiance_kW_cm2=I_win_W_m2 / 1e7,
        speck_10um_burn_time_ms=t_burn_ms,
        verdict="PARTIAL_KILL_MITIGATED",
        mitigation="Mandatory positive-pressure N2 cross-jet air curtain + quick-swap sacrificial quartz cassette (included in CAD) + recessed optics.",
    )


def attack_2_kerf_spallation_and_overburden():
    """Attack B2: Beam clip, spallation vs melt irradiance window, and mountain overburden clamping."""
    # 1. Beam-clip kill of naive 3 mm x 1 m full kerf at M^2 = 25
    D_max_3mm_M25 = math.pi * (0.003 ** 2) / (4.0 * 25.0 * 1.03e-6)

    # 2. Spallation vs melting window:
    # For clean solid-flake spallation (avoiding molten glassy crust!), surface must reach
    # dT_spall ~ 350 K over a grain-scale thermal skin depth L_th ~ 200 um BEFORE reaching T_melt (1200 C):
    #   L_th = sqrt(4 * alpha_th * t_d) = 200e-6 m  =>  t_d = L_th^2 / (4 * alpha_th)
    alpha_th = 1.8 / (2900.0 * 840.0)
    L_grain = 200e-6
    t_dwell = (L_grain ** 2) / (4.0 * alpha_th)
    # Absorbed flux needed to reach dT = 400 K (spall) vs 1180 K (melt) in time t_dwell:
    #   q = dT * k * sqrt(pi) / (2 * sqrt(alpha_th * t_dwell)) = dT * k * sqrt(pi) / L_grain
    I_spall_opt_kW_cm2 = (400.0 * 1.8 * math.sqrt(math.pi) / (L_grain * 0.85)) / 1e7
    I_melt_onset_kW_cm2 = (1180.0 * 1.8 * math.sqrt(math.pi) / (L_grain * 0.85)) / 1e7

    # 3. Mountain overburden clamping stress at depth H = 10 m, 50 m, 200 m of basalt roof:
    #   sigma_v = rho * g * H; horizontal clamping sigma_h ~ (nu / (1 - nu)) * sigma_v = sigma_v / 3
    overburden = {}
    for H in (5.0, 20.0, 100.0):
        sv_MPa = 2900.0 * 9.81 * H / 1e6
        sh_MPa = sv_MPa / 3.0
        # Extra wedge force to overcome horizontal clamping over 1 m^2 block face (1000 kN per MPa!)
        F_clamp_kN = sh_MPa * 1000.0
        overburden[f"H={int(H)}m"] = dict(sigma_v_MPa=sv_MPa, sigma_h_MPa=sh_MPa, extra_wedge_force_kN=F_clamp_kN)

    return dict(
        naive_3mm_1m_kerf_Dmax_m=D_max_3mm_M25,
        naive_3mm_full_kerf_status="KILLED at M^2=25 (clips at 0.275 m << 1.0 m)",
        hybrid_12cm_starter_kerf_status="SURVIVES (5 mm kerf D_max=0.763 m >> 0.12 m)",
        spallation_dwell_ms=t_dwell * 1e3,
        I_spall_optimal_kW_cm2=I_spall_opt_kW_cm2,
        I_melt_glaze_kW_cm2=I_melt_onset_kW_cm2,
        spallation_warning="Focused stationary 20 kW on 5 mm spot gives 102 kW/cm^2 >> 2.2 kW/cm^2 melt onset -> MUST fast-scan/wobble at ~1-2 m/s or defocus to stay in clean spallation regime!",
        overburden_clamping=overburden,
        overburden_verdict="Open-top Kailasa trench / shallow cliff (H <= 20 m): clamping <= 0.19 MPa (<=190 kN, manageable). Deep tunnel (H >= 100 m): clamping ~1 MPa (~1000 kN) + roof-fall hazard -> requires deep mining bolting!",
    )


def attack_3_lava_printing_cooldown_and_rebar():
    """Attack B3: Final cooldown of a 30 m^3 wall from 680 C -> 20 C, vesiculation, and seismic ductility."""
    # Even after petrurgic crystallization (100% crystal at 700 C), cooling the 25 cm thick wall from
    # T_g = 680 C to 20 C without exceeding Hasselman dT_crit_hood = 164 K (or conservative dT_internal <= 40 K):
    # Parabolic internal temperature difference of a slab of half-thickness L cooled at constant rate R:
    #   dT_int = R * L^2 / (2 * alpha_th)  =>  R_max = 2 * alpha_th * dT_allow / L^2
    alpha_th = 1.8 / (2900.0 * 950.0)
    L_half = 0.125
    dT_allow = 18.7 / 1.5  # conservative safety factor 1.5 below rigid dT_crit = 18.7 K -> 12.5 K internal drop!
    R_max_K_s = 2.0 * alpha_th * dT_allow / (L_half ** 2)
    t_cooldown_hr = (680.0 - 20.0) / R_max_K_s / 3600.0

    # Structural seismic check: unreinforced stone wall tensile stress under 0.4g lateral earthquake
    # Moment at base of 3 m tall, 0.25 m thick cantilever wall: M = (0.4 * rho * g * t * H) * (H/2)
    # Section modulus S = t^2 / 6 -> bending tensile stress sigma_b = 3 * 0.4 * rho * g * H^2 / t
    # Minus gravity compression sigma_g = rho * g * H
    H_w, t_w = 3.0, 0.25
    sigma_bend_MPa = (3.0 * 0.4 * 2900.0 * 9.81 * (H_w ** 2) / t_w) / 1e6
    sigma_grav_MPa = (2900.0 * 9.81 * H_w) / 1e6
    net_tensile_MPa = sigma_bend_MPa - sigma_grav_MPa

    return dict(
        max_safe_final_cooldown_rate_K_hr=R_max_K_s * 3600.0,
        final_cooldown_time_from_680C_hr=t_cooldown_hr,
        vesiculation_hazard="Above 1350 C basalt Fe2O3 reduces to Fe3O4 + O2 bubbles + adsorbed H2O boils -> MUST pre-dry crushed basalt powder at 300 C and cap melt pool <= 1300 C.",
        seismic_0p4g_net_tensile_MPa=net_tensile_MPa,
        seismic_verdict="Monolithic basalt survives static compression (200+ MPa) and modest 0.4g bending (~1.1 MPa < 14 MPa intact), BUT any single brittle microcrack has zero ductility -> MUST use compression arches/domes OR lay continuous basalt-fiber rebar between printed courses!",
    )


def attack_4_bna_thz_roughness_and_temp():
    """Attack B4: Roughness wipeout (Theorem 4B), hot-rock opacity, and 1-m cliff depth limit."""
    # Exact Kirchhoff attenuation at 1.27 THz (lam = 236.6 um) on rough spalled basalt (sigma_h = 300 um, n = 2.42)
    lam_127 = 0.299792458 / 1.27
    n_b = 2.42
    atten_rough_127 = math.exp(-((2.0 * math.pi * (n_b - 1.0) * 0.30 / lam_127) ** 2))
    atten_smooth_050 = math.exp(-((2.0 * math.pi * (n_b - 1.0) * 0.03 / (0.299792458 / 0.50)) ** 2))
    return dict(
        kirchhoff_rough_300um_at_1p27THz=atten_rough_127,
        kirchhoff_smooth_30um_at_0p50THz=atten_smooth_050,
        killed_claim="BNA 1.27 THz scanning of rough spalled quarry cuts (sigma_h >= 0.3 mm) is KILLED (attenuation ~ 1e-55!).",
        killed_claim_2="BNA THz scanning directly inside an 800-1200 C melt pool is KILLED (hot-rock horizon < 2 mm).",
        killed_claim_3="BNA THz cannot map 1-meter deep cliff faults (max horizon = 10-14 mm at 0.3-0.5 THz in dry smooth basalt).",
        surviving_role="SURVIVES & EXCELS as a smooth-layer NDT scanner (sigma_h <= 40 um, T <= 300 C) behind the annealing hood for 3D-printed petrurgic basalt (detecting 50 um delamination cracks at 3-14 mm depth with SNR ~ 170, plus crystal-vs-glass phase verification). Pair with 1-3 GHz GPR for meter-deep mountain faults!",
    )


def attack_5_cad_robot_reaction_force():
    """Attack CAD Head: 520 kN (53 ton) wedge force vs 6-axis industrial robot wrist payload!"""
    # A KUKA KR 500 wrist handles ~5 kN continuous / ~15 kN peak -- 520 kN would snap the robot arm instantly!
    return dict(
        attack="520 kN (53 ton) hydraulic wedge force vs industrial robot wrist limit (~15 kN)",
        naive_push_wedge_status="KILLED if the robot arm tries to push the wedge against the rock!",
        mandatory_cad_fix="Use an OPPOSED TWIN-FEATHER INTERNAL HYDRAULIC SPLITTER (standard Darda quarry splitter principle): cylinder pulls central wedge BETWEEN two opposed feathers seated inside the 5 mm x 120 mm kerf. 100% of the 520 kN splitting force reacts internally between the two slot walls -> net reaction force on the robot wrist = ~0 kN (only holds 30-50 kg cylinder weight)!",
    )


def main():
    a1 = attack_1_optics_and_m2()
    a2 = attack_2_kerf_spallation_and_overburden()
    a3 = attack_3_lava_printing_cooldown_and_rebar()
    a4 = attack_4_bna_thz_roughness_and_temp()
    a5 = attack_5_cad_robot_reaction_force()

    print("=== HOSTILE ADVERSARIAL AUDIT: WHAT BREAKS VS WHAT SURVIVES ===\n")
    print("[ATTACK 1 - Optics & Dust]")
    print(f"  10 um basalt speck on 100 kW window burns in {a1['speck_10um_burn_time_ms']:.2f} ms -> {a1['verdict']}")
    print(f"  Fix: {a1['mitigation']}\n")

    print("[ATTACK 2 - Kerf Clipping, Spallation Window & Overburden]")
    print(f"  Naive 3 mm x 1 m kerf @ M^2=25: {a2['naive_3mm_full_kerf_status']}")
    print(f"  Hybrid 5 mm x 12 cm starter kerf: {a2['hybrid_12cm_starter_kerf_status']}")
    print(f"  Spallation optimal I = {a2['I_spall_optimal_kW_cm2']:.2f} kW/cm^2, melt glaze > {a2['I_melt_glaze_kW_cm2']:.2f} kW/cm^2 (dwell {a2['spallation_dwell_ms']:.1f} ms)")
    print(f"  Warning: {a2['spallation_warning']}")
    print(f"  Overburden: {a2['overburden_verdict']}\n")

    print("[ATTACK 3 - Lava 3D Printing Cooldown, Bubbles & Seismic Ductility]")
    print(f"  Final cooldown (680 C -> 20 C, internal dT <= 12.5 K): max rate {a3['max_safe_final_cooldown_rate_K_hr']:.1f} K/hr -> {a3['final_cooldown_time_from_680C_hr']:.1f} hr ({a3['final_cooldown_time_from_680C_hr']/24:.1f} days!)")
    print(f"  Bubbles: {a3['vesiculation_hazard']}")
    print(f"  Seismic (0.4g): net tensile = {a3['seismic_0p4g_net_tensile_MPa']:.2f} MPa -> {a3['seismic_verdict']}\n")

    print("[ATTACK 4 - BNA THz Roughness Wipeout & Temperature/Depth Limits]")
    print(f"  Rough 300 um @ 1.27 THz Kirchhoff factor = {a4['kirchhoff_rough_300um_at_1p27THz']:.2e} (TOTAL WIPEOUT!)")
    print(f"  Smooth 30 um @ 0.50 THz Kirchhoff factor = {a4['kirchhoff_smooth_30um_at_0p50THz']:.3f} (CLEAN!)")
    print(f"  Killed: {a4['killed_claim']}")
    print(f"  Killed: {a4['killed_claim_2']}")
    print(f"  Surviving role: {a4['surviving_role']}\n")

    print("[ATTACK 5 - CAD Robot Wrist Reaction Force]")
    print(f"  {a5['naive_push_wedge_status']}")
    print(f"  Mandatory mechanical fix: {a5['mandatory_cad_fix']}")

    out = dict(attack1=a1, attack2=a2, attack3=a3, attack4=a4, attack5=a5)
    (ROOT / "hostile_audit_results.json").write_text(json.dumps(out, indent=2))
    print(f"\nSaved {ROOT / 'hostile_audit_results.json'}")


if __name__ == "__main__":
    main()
