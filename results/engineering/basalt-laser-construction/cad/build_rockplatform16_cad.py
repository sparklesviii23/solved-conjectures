"""Parametric 3D B-Rep CAD Generator for RockPlatform-16:
Realistic 16 m x 16 m Mountain-Spanning Bolted Steel Warren-Truss Gantry Platform
with 4 Telescoping Rock-Anchored Outrigger Legs, Reorganized 4-Quadrant Flat Top Utility Deck,
Under-Deck X-Y-Z Dual RockHead-4B Gantry + 5-Ton Block Hoist, Over a Sloped Basalt Hillside!

Units: meters scaled 1:100 in mm (1 m = 100 mm -> 1,600 mm x 1,600 mm CAD assembly so STEP & viewport
stay super crisp and fast; exact 1:100 scale noted in BOM & title, or 1:1000 = 16 m!).
Actually let's build at TRUE 1:1 MILLIMETER SCALE (16,000 mm x 16,000 mm) so every beam, leg,
cabinet, and RockHead-4B is 100% REAL-WORLD 1:1 ENGINEERING DIMENSIONS!
"""
import json
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from build123d import (
    Box,
    Color,
    Compound,
    Cylinder,
    Location,
    export_step,
    export_stl,
)

OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(parents=True, exist_ok=True)


def build_rockplatform16():
    """All dimensions in TRUE 1:1 MILLIMETERS (16,000 mm = 16.0 m).
    Coordinate system:
      - Z = 0: Reference datum at top of basalt house excavation bench
      - Z = +4,200 .. +5,400 mm: 1.2 m deep S355 steel Warren-truss platform deck
      - Z = +5,400 mm: Flat top utility deck floor (4 organized equipment quadrants!)
      - Z = +3,600 .. +4,200 mm: Under-deck X-Y crane bridge rails
      - Z = +100 .. +3,600 mm: Dual 200x200 mm Z-masts + RockHead-4B units + 5-ton block hoist!
    """
    parts = {}

    # ------------------------------------------------------------------
    # 1. 16 m x 16 m Bolted S355 Steel Space-Frame Platform Deck (Z = 4200 .. 5400 mm)
    # ------------------------------------------------------------------
    # Perimeter + cross main girders forming 4 quadrants around central 2 m x 12 m festoon slot!
    # Outer perimeter beams (4 sides, 300 mm wide x 1200 mm deep truss chords)
    b_n = Location((0, 7850, 4800)) * Box(16000, 300, 1200)
    b_s = Location((0, -7850, 4800)) * Box(16000, 300, 1200)
    b_w = Location((-7850, 0, 4800)) * Box(300, 15400, 1200)
    b_e = Location((7850, 0, 4800)) * Box(300, 15400, 1200)
    # Central festoon-slot longitudinal spine girders (at X = -1150 and X = +1150)
    s_l = Location((-1150, 0, 4800)) * Box(300, 15400, 1200)
    s_r = Location((1150, 0, 4800)) * Box(300, 15400, 1200)
    # Transverse cross-beams dividing North/South quadrants (at Y = 0 and Y = +/-6000)
    c_mid_l = Location((-4500, 0, 4800)) * Box(6400, 300, 1200)
    c_mid_r = Location((4500, 0, 4800)) * Box(6400, 300, 1200)
    c_n = Location((0, 6150, 4800)) * Box(2000, 300, 1200)
    c_s = Location((0, -6150, 4800)) * Box(2000, 300, 1200)
    # Flat steel top deck plating (Z = 5300 .. 5400 mm, leaving central 2000 x 12000 mm festoon slot open!)
    deck_w = Location((-4500, 0, 5350)) * Box(6700, 15400, 100)
    deck_e = Location((4500, 0, 5350)) * Box(6700, 15400, 100)
    deck_n = Location((0, 6950, 5350)) * Box(2300, 1500, 100)
    deck_s = Location((0, -6950, 5350)) * Box(2300, 1500, 100)
    truss_deck = (b_n + b_s + b_w + b_e + s_l + s_r + c_mid_l + c_mid_r + c_n + c_s
                  + deck_w + deck_e + deck_n + deck_s)
    truss_deck.label = "Steel_16x16m_WarrenTruss_Platform"
    truss_deck.color = Color(0.42, 0.46, 0.52)
    parts["truss_deck"] = (truss_deck, "16x16 m S355 bolted steel Warren-truss deck + central 2x12 m festoon slot")

    # ------------------------------------------------------------------
    # 2. Four Telescoping Hydraulic Rock-Anchored Outrigger Legs (Leveled on Sloped Mountain!)
    # ------------------------------------------------------------------
    # Uphill North legs (Y = +7850) reach Z = +800 mm; Downhill South legs (Y = -7850) reach Z = -1200 mm!
    legs = None
    leg_specs = [
        (-7850, 7850, 800),    # NW uphill
        (7850, 7850, 800),     # NE uphill
        (-7850, -7850, -1200), # SW downhill (extended 2 m longer!)
        (7850, -7850, -1200),  # SE downhill
    ]
    for lx, ly, z_foot in leg_specs:
        # Upper outer tube (Z = 2200 .. 4200, flush under truss bottom Z=4200)
        outer = Location((lx, ly, 3200)) * Cylinder(200, 2000)
        # Inner telescoping hydraulic ram (Z = z_foot + 200 .. 2200)
        ram_h = 2200 - (z_foot + 200)
        ram = Location((lx, ly, (z_foot + 200) + ram_h / 2.0)) * Cylinder(140, ram_h)
        # Articulated basalt rock-anchor footpad (800 x 800 x 200 mm)
        foot = Location((lx, ly, z_foot + 100)) * Box(800, 800, 200)
        leg_i = outer + ram + foot
        legs = leg_i if legs is None else (legs + leg_i)
    legs.label = "Four_Telescoping_RockAnchored_Outriggers"
    legs.color = Color(0.86, 0.62, 0.14)
    parts["outrigger_legs"] = (legs, "4x telescoping hydraulic rock-anchored legs (auto-levels up to 30 deg slope)")

    # ------------------------------------------------------------------
    # 3. REORGANIZED FLAT TOP DECK — ALL 4 EQUIPMENT QUADRANTS (Seated Flush on Z = 5400 mm!)
    # ------------------------------------------------------------------
    # Q1 (North-West: X = -6500..-2000, Y = +1500..+6500) — Optical & Microwave Power
    laser_cab = Location((-5200, 4800, 6300)) * Box(1400, 1100, 1800)   # 20 kW 1030 nm Fiber Laser
    chiller = Location((-3100, 4800, 6200)) * Box(1500, 1100, 1600)     # Dual-circuit Dew-Point-Tracking Chiller
    mw_rack = Location((-4200, 2500, 6250)) * Box(1800, 1000, 1700)     # 10 kW 2.45 GHz MW + Dummy Load
    q1_opt = laser_cab + chiller + mw_rack
    q1_opt.label = "Q1_NW_Laser_Chiller_MW_PowerDeck"
    q1_opt.color = Color(0.20, 0.54, 0.78)
    parts["q1_optics_power"] = (q1_opt, "Q1 (NW): 20 kW fiber laser + dew-point DI chiller + 10 kW 2.45 GHz MW rack")

    # Q2 (North-East: X = +2000..+6500, Y = +1500..+6500) — 160 kVA Generator + PLC/SIL-3 Control Cabin
    gen_160kva = Location((4800, 4800, 6400)) * Box(2600, 1300, 2000)   # Upgraded 160 kVA Generator + LFP Peak Shaver!
    plc_cabin = Location((4500, 2300, 6500)) * Box(2400, 1600, 2200)    # Switchgear + EtherCAT PLC + SIL-3 Interlock Cabin
    q2_ctrl = gen_160kva + plc_cabin
    q2_ctrl.label = "Q2_NE_160kVA_Gen_And_SIL3_ControlCabin"
    q2_ctrl.color = Color(0.22, 0.66, 0.44)
    parts["q2_power_ctrl"] = (q2_ctrl, "Q2 (NE): Upgraded 160 kVA generator/LFP bus + SIL-3 PLC & BNA control cabin")

    # Q3 (South-West: X = -6500..-2000, Y = -6500..-1500) — 1,400-Bar Hydraulics + PSA N2 + CDA Compressor
    uhp_hyd = Location((-5200, -2800, 6000)) * Box(1400, 1000, 1200)    # 1,400-bar UHP Hydraulic Powerpack
    psa_n2 = Location((-3100, -2800, 6200)) * Box(1200, 1000, 1600)     # 4.5 kW On-Site PSA N2 Generator
    cda_comp = Location((-4200, -5000, 6150)) * Box(1800, 1100, 1500)   # Oil-Free Mach-2 CDA Screw Compressor
    q3_fluid = uhp_hyd + psa_n2 + cda_comp
    q3_fluid.label = "Q3_SW_1400Bar_Hyd_PSA_N2_CDA"
    q3_fluid.color = Color(0.78, 0.28, 0.22)
    parts["q3_hyd_pneum"] = (q3_fluid, "Q3 (SW): 1,400-bar UHP hydraulic pack + 4.5 kW PSA N2 + CDA compressor")

    # Q4 (South-East: X = +2000..+6500, Y = -6500..-1500) — 350 C Powder Pre-Dryer + Cure Blanket Rack
    hopper = Location((3600, -3200, 6500)) * Cylinder(750, 2200)        # 350 C Fluidized Powder Pre-Dryer & 500 kg Hopper
    blanket_rack = Location((5400, -4200, 6100)) * Box(1600, 2200, 1400) # Drop-On Modular Ceramic-Fiber Cure Blanket Rack
    q4_mat = hopper + blanket_rack
    q4_mat.label = "Q4_SE_350C_PowderDryer_BlanketRack"
    q4_mat.color = Color(0.84, 0.78, 0.66)
    parts["q4_feedstock"] = (q4_mat, "Q4 (SE): 350 C fluidized basalt dryer + grounded SS lines + ceramic blanket rack")

    # ------------------------------------------------------------------
    # 4. UNDER-DECK X-Y-Z GANTRY BRIDGE + DUAL 200x200 mm Z-MASTS + 2x RockHead-4B + 5-TON HOIST
    # ------------------------------------------------------------------
    # Dual X-axis HEB-240 crane rails suspended flush under truss at Z = 3900 .. 4200 mm
    rail_l = Location((-6500, 0, 4050)) * Box(300, 14200, 300)
    rail_r = Location((6500, 0, 4050)) * Box(300, 14200, 300)
    # Traveling Y-axis gantry bridge spanning X = -6500 .. +6500 at Y = 0, Z = 3500 .. 3900 mm
    y_bridge = Location((0, 0, 3700)) * Box(13300, 600, 400)
    # Parallel 5-ton block-hoist bridge at Y = -3200, Z = 3500 .. 3900 mm
    hoist_bridge = Location((0, -3200, 3700)) * Box(13300, 450, 400)
    # Two stiff upgraded 200x200 mm Z-axis telescoping masts (f1 = 20 Hz!) hanging down to Z = 600 mm
    mast_1 = Location((-2400, 0, 2050)) * Box(220, 220, 2900)
    mast_2 = Location((2400, 0, 2050)) * Box(220, 220, 2900)
    gantry = rail_l + rail_r + y_bridge + hoist_bridge + mast_1 + mast_2
    gantry.label = "UnderDeck_XYZ_Gantry_200mm_Masts"
    gantry.color = Color(0.92, 0.48, 0.12)
    parts["underdeck_gantry"] = (gantry, "Under-deck X-Y rails + stiff 200 mm Z-masts (20 Hz) + 5-ton hoist bridge")

    # Two RockHead-4B Toolheads mounted flush under the two Z-masts (Z = 200 .. 600 mm)
    rh_1 = Location((-2400, 0, 400)) * Box(320, 280, 400)
    rh_2 = Location((2400, 0, 400)) * Box(320, 280, 400)
    heads = rh_1 + rh_2
    heads.label = "Dual_RockHead4B_Laser_Splitter_Carriages"
    heads.color = Color(0.18, 0.72, 0.90)
    parts["dual_rockheads"] = (heads, "2x synchronized RockHead-4B units pointing down at basalt bedrock")

    # 5-Ton Hoist Trolley + Cable + Hoisted 1.0 x 1.0 x 0.25 m Basalt Wall Block (725 kg!)
    hoist_trolley = Location((1200, -3200, 3250)) * Box(700, 600, 500)
    hoist_cable = Location((1200, -3200, 2200)) * Cylinder(35, 1600)
    hoisted_block = Location((1200, -3200, 1275)) * Box(1000, 1000, 250)
    hoist_assy = hoist_trolley + hoist_cable + hoisted_block
    hoist_assy.label = "FiveTon_BlockHoist_With_725kg_BasaltBlock"
    hoist_assy.color = Color(0.32, 0.34, 0.38)
    parts["block_hoist"] = (hoist_assy, "5-ton overhead hoist lifting freshly split 725 kg basalt block")

    # ------------------------------------------------------------------
    # 5. Contextual Sloped Volcanic Basalt Mountain & Partially Carved House Trench!
    # ------------------------------------------------------------------
    # Stepped mountain slope matching the uphill (+800) and downhill (-1200) outrigger feet
    mtn_uphill = Location((0, 5500, -600)) * Box(18000, 7000, 2800)     # Top at Z = +800 mm (meets uphill feet!)
    mtn_bench = Location((0, -500, -1400)) * Box(18000, 5000, 2800)     # Top at Z = 0 mm (main house bench!)
    mtn_downhill = Location((0, -6000, -2600)) * Box(18000, 6000, 2800) # Top at Z = -1200 mm (meets downhill feet!)
    house_cut = Location((0, 0, -400)) * Box(8000, 6000, 1200)          # Partially excavated basalt house trench
    mountain = (mtn_uphill + mtn_bench + mtn_downhill) - house_cut
    mountain.label = "Sloped_Basalt_Mountain_And_House_Excavation"
    mountain.color = Color(0.22, 0.23, 0.25)
    parts["mountain"] = (mountain, "Context: Sloped volcanic basalt mountain with partially carved house bench")

    return parts


def render_sheet(parts):
    fig = plt.figure(figsize=(16, 10), dpi=180)
    fig.patch.set_facecolor("#0f141c")
    views = [
        ("Isometric Mountain View (16x16 m Platform on Sloped Basalt)", 24, 38, True),
        ("Isometric Top-Deck Utility Layout (4 Balanced Quadrants)", 42, -135, False),
        ("Side Elevation (Y-Z: Uneven Mountain Outrigger Leveling!)", 0, 0, True),
        ("Front Elevation (X-Z: Under-Deck Dual RockHead-4B + 5-Ton Hoist)", 0, -90, True),
    ]
    meshes = {}
    for key, (shape, _) in parts.items():
        verts, tris = shape.tessellate(35.0)
        V = np.array([(v.X, v.Y, v.Z) for v in verts], dtype=np.float64) / 1000.0  # plot in meters!
        F = np.array(tris, dtype=np.int32)
        ct = tuple(shape.color)
        rgba = (float(ct[0]), float(ct[1]), float(ct[2]), 0.92 if key != "mountain" else 0.45)
        meshes[key] = (V, F, rgba)

    for idx, (title, elev, azim, inc_mtn) in enumerate(views, 1):
        ax = fig.add_subplot(2, 2, idx, projection="3d")
        ax.set_facecolor("#151c27")
        all_pts = []
        for key, (V, F, rgba) in meshes.items():
            if key == "mountain" and not inc_mtn:
                continue
            poly = Poly3DCollection(V[F], facecolor=rgba, edgecolor=(0.05, 0.05, 0.07, 0.14), linewidth=0.14)
            ax.add_collection3d(poly)
            all_pts.append(V)
        pts = np.vstack(all_pts)
        mins, maxs = pts.min(axis=0), pts.max(axis=0)
        mid = 0.5 * (mins + maxs)
        span = 0.54 * float(np.max(maxs - mins))
        ax.set_xlim(mid[0] - span, mid[0] + span)
        ax.set_ylim(mid[1] - span, mid[1] + span)
        ax.set_zlim(mid[2] - span, mid[2] + span)
        ax.view_init(elev=elev, azim=azim)
        ax.set_title(title, color="#e6edf3", fontsize=11, fontweight="bold", pad=8)
        ax.set_xlabel("X [m]", color="#9aa6b2", fontsize=8)
        ax.set_ylabel("Y [m]", color="#9aa6b2", fontsize=8)
        ax.set_zlabel("Z [m]", color="#9aa6b2", fontsize=8)
        ax.tick_params(colors="#8b949e", labelsize=7)
        for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
            pane.set_facecolor((0.10, 0.13, 0.18, 0.8))
            pane.set_edgecolor((0.25, 0.30, 0.38, 0.4))

    fig.suptitle(
        "RockPlatform-16 — Realistic 16x16 m Mountain-Spanning Basalt Fabrication Gantry Platform\n"
        "4 Telescoping Rock-Anchored Legs  |  4-Quadrant Flat Power/Utility Deck  |  Dual RockHead-4B + 5-Ton Block Hoist Underneath",
        color="#f0f6fc", fontsize=12.5, fontweight="bold", y=0.98
    )
    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    out_png = OUT / "rockplatform16_orthographic.png"
    fig.savefig(out_png, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return out_png


def main():
    parts = build_rockplatform16()
    plat_shapes = []
    all_shapes = []
    for key, (shape, desc) in parts.items():
        all_shapes.append(shape)
        if key != "mountain":
            plat_shapes.append(shape)

    plat_comp = Compound(plat_shapes)
    plat_comp.label = "RockPlatform16_Structure"
    full_comp = Compound(all_shapes)
    full_comp.label = "RockPlatform16_On_Mountain"

    export_step(plat_comp, str(OUT / "rockplatform16_only.step"))
    export_step(full_comp, str(OUT / "rockplatform16_assembly.step"))
    export_stl(full_comp, str(OUT / "rockplatform16_assembly.stl"), tolerance=15.0)
    render_sheet(parts)
    print("=== ROCKPLATFORM-16 1:1 3D B-REP CAD GENERATED ===")
    print("  Platform STEP :", OUT / "rockplatform16_only.step")
    print("  Assembly STEP :", OUT / "rockplatform16_assembly.step")
    print("  Blueprint PNG :", OUT / "rockplatform16_orthographic.png")


if __name__ == "__main__":
    main()
