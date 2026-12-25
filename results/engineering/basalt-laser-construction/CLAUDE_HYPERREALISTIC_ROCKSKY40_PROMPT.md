# Hyper-Realistic Blender Cycles PBR & CAD Master Prompt — `RockSky-40` Rev 2

*(Copy everything below the line and paste directly into Claude to generate a photorealistic Blender 4.x/5.x Cycles Python `bpy` scene and/or ultra-detailed multi-body CAD assembly of `RockSky-40` Rev 2.)*

---

You are a senior mechanical/aerospace CAD engineer and photorealistic technical-visualization artist specializing in Blender Cycles (Python `bpy` scripting) and industrial heavy-machinery CAD.

Build a **100% physically realistic, zero-sci-fi, museum-grade 1:1 scale 3D model and photorealistic Blender Cycles render** of **`RockSky-40` Rev 2** — a real-world **40 m × 40 m cable-suspended mountain laser-construction & rock-quarrying platform** hanging over a steep volcanic basalt mountain canyon while actively building a monolithic `10 m × 10 m × 3 m` petrurgic basalt house below it.

Every single dimension, cable geometry, structural safety factor, and mechanical/electrical subsystem below has been mathematically simulated, hostile-audited, and verified in OpenCASCADE and Lean 4. **Do not invent sci-fi hover thrusters, glowing neon rings, floating holograms, or impossible cantilevers.** Model real bolts, welded gusset plates, wire-rope sheaves, braided Dyneema cables, hydraulic hoses, cable-carrier chains, industrial junction boxes, heat exchangers, and weathered volcanic basalt.

---

## 1. EXACT 1:1 COORDINATE SYSTEM & GEOMETRY (METERS, Z-UP)

- **Origin `(0, 0, 0)`**: Center floor of the excavated `10 m × 10 m` basalt house bench.
- **Terrain (`68 m × 68 m` Volcanic Basalt Mountainside)**:
  - Steep columnar/fractured dark-charcoal volcanic basalt canyon rising uphill toward `+Y`:
    - Central excavated house bench at `Z = 0.0 m` (`X ∈ [-12, +12]`, `Y ∈ [-12, +12]`) with visible rock-cut chisel/spallation benches, loose crushed basalt talus piles, and stacked `1.0 × 0.5 × 0.5 m` (`725 kg`) laser-split basalt monoliths.
    - Uphill North mountain terrace (`Y ≥ +12 m`) stepping up to `Z = +2.0 m` at the North pylons and rising steeply to a rugged `Z = +6.5 m` volcanic ridge behind `Y = +26 m`.
    - Flat gravel-leveled West ridge pad at `X = -27.5 m, Y = +4.0 m, Z = +2.0 m` for the heavy ground power & utility trailer.
    - Sculpt organic geological stratification, fractured basalt ledges, scree boulders, sparse alpine moss/lichen tufts, and subtle dust trails (using procedural Voronoi/Noise displacement + triplanar PBR rock shaders — NO blocky boxes!).

- **Partially Constructed Monolithic Basalt House (`10.0 m × 10.0 m`, rising to `Z = 2.4 m`)**:
  - Perimeter `250 mm` thick walls at `X = ±4.875 m`, `Y = ±4.875 m` (`Z = 0..2.4 m`), `2.2 m` wide front doorway cutout on the South wall (`Y = -4.875 m`), `2.2 × 1.1 m` side window openings on East & West walls, and an interior `200 mm` structural shear wall running along `Y = 0` (`Z = 0..2.2 m`).
  - Surface texture: fine horizontal `3 mm` laser-sintered petrurgic basalt strata (matte dark crystalline charcoal gray, NOT glossy black glass) with embedded vertical `Ø 12 mm` basalt-fiber rebar stubs wrapped in white `25 mm` hydrated-gypsum fire-sleeves protruding `0.4 m` above the walls, and removable white ceramic-fiber thermal annealing blankets draped over the completed North wall section.
  - **Active Work Zone (`(0, 0, 2.23 m)`)**: Directly beneath the suspended toolheads, render a realistic `1.8 m × 0.18 m` glowing incandescent **`1,250 °C` basalt melt/sintering bead** (blackbody emission `1,520 K`, bright orange-white core fading to dull cherry-red trailing crust, casting warm real orange bounce-light up onto the copper nozzles and underside of the drop-skirt!).

---

## 2. FOUR BACK-STAYED A-FRAME CORNER STEEL PYLONS (`40 m × 40 m` SPAN)

Place 4 heavy industrial **S355 structural steel A-frame lattice pylons** (powder-coated weathered **industrial safety orange `#D96814`** with chipped edges, galvanized bolted flange plates, climbing ladder cages, and aviation red obstruction beacons on top):
- **Corners**:
  - `SW`: `(-20.0, -20.0)` on rock ledge `Z = 0.0 m`
  - `SE`: `(+20.0, -20.0)` on rock ledge `Z = 0.0 m`
  - `NE`: `(+20.0, +20.0)` on uphill bench `Z = +2.0 m`
  - `NW`: `(-20.0, +20.0)` on uphill bench `Z = +2.0 m`
- **Pylon Details (each corner)**:
  - Twin splayed `Ø 320 mm` tubular steel legs (`4.4 m` base splay converging to `1.6 m` at `Z = 16.0 m`) welded with K-bracing cross-struts and bolted onto twin `1.2 × 1.2 m` steel baseplates anchored into bedrock via `4 × M36` threaded rock-anchor rods + hex nuts.
  - **Base Dual-Drum Servo Winch House (`1.8 × 1.8 × 1.4 m`)**: Bolted on a steel skid between the A-frame legs; houses two grooved steel winch drums (`Ø 600 mm`), `15 kW` AC servo motors with cooling fins, spring-applied hydraulic fail-safe disk brakes, yellow warning decals, and an IP66 NEMA stainless electrical control box.
  - **Top Sheave-Head Assembly (`Z = 15.4 .. 16.6 m`)**: Bolted steel box-girder head with two articulated fairlead swivel pulleys at exact chiral elevations (`Z = 16.4 m` HIGH and `Z = 15.6 m` LOW), load-cell shackle pins (`2 ms` cable-drop sensors), and a `Z = 17.2 m` upper saddle peak for the heavy Blondin skyline.
  - **Dual `45°` Rear Guy Back-Stays**: Two twin `24 mm` IWRC galvanized steel wire ropes running from each pylon head (`Z = 16.5 m`) outward at `45°` to two massive `1.4 × 1.4 × 0.7 m` poured-concrete/steel rock-anchor blocks grouted into the outer basalt ridge (`±29.5 m`), complete with heavy forged turnbuckles, thimbles, and wire-rope clips.

---

## 3. CHIRAL COGIRO 8-PATH TWIN-ROPE SUSPENSION (EXACT NON-CROSSING GEOMETRY!)

Model **8 taut suspension paths** (each path is a **twin-parallel pair of `Ø 10 mm` braided light-silver/cyan UHMWPE Dyneema SK78 synthetic ropes** spaced `60 mm` apart, transitioning to heat-resistant braided khaki Nomex/ceramic thermal sleeves on the bottom `3.0 m` near the platform), with subtle realistic `60 mm` parabolic catenary sag.

**CRITICAL CHIRAL LAYER SEPARATION (ZERO CABLE RUB!):**
- All **4 Clockwise (CW) paths** run on the **HIGH layer** (`Z_pylon = 16.4 m` → `Z_platform = 4.20 m`):
  1. `SW (-20.0, -18.8, 16.4)` → Platform `NW (-1.525, +1.525, 4.20)`
  2. `SE (+18.8, -20.0, 16.4)` → Platform `SW (-1.525, -1.525, 4.20)`
  3. `NE (+20.0, +18.8, 16.4)` → Platform `SE (+1.525, -1.525, 4.20)`
  4. `NW (-18.8, +20.0, 16.4)` → Platform `NE (+1.525, +1.525, 4.20)`
- All **4 Counter-Clockwise (CCW) paths** run on the **LOW layer** (`Z_pylon = 15.6 m` → `Z_platform = 3.70 m`):
  5. `SW (-18.8, -20.0, 15.6)` → Platform `SE (+1.525, -1.525, 3.70)`
  6. `SE (+20.0, -18.8, 15.6)` → Platform `NE (+1.525, +1.525, 3.70)`
  7. `NE (+18.8, +20.0, 15.6)` → Platform `NW (-1.525, +1.525, 3.70)`
  8. `NW (-20.0, +18.8, 15.6)` → Platform `SW (-1.525, -1.525, 3.70)`

*(Note: Every single cable stays `≥ 3.4 m` clear above the rising `2.4–3.0 m` basalt house walls and `≥ 436 mm` clear of every other cable!)*

---

## 4. SUSPENDED `3.2 m × 3.2 m` PRECISION PLATFORM (`800 kg`) + TWIN `RockHead-4B` TOOLHEADS

Hovering cleanly at center **`(0, 0, Z_CoM = 3.45 m)`** directly above the active glowing melt strip:
- **Open Space-Frame Chassis**: Machined dark matte **carbon-fiber/Al-7075 space-frame** (`3.2 × 3.2 m`) with 4 billet aluminum corner clevis towers (`Z = 3.00 .. 4.30 m`) holding twin forged stainless steel load-sharing equalizer shackles (one at `Z = 4.20 m`, one at `Z = 3.70 m`).
- **Low-Slung `560 kg` Stabilizing Ballast Keel (`Z = 3.00 .. 3.30 m`)**: Dark gunmetal bolted steel perimeter frame plate underneath the chassis for pendulum stability.
- **Top Instrumentation Deck (`Z = 3.30 .. 4.60 m`)**:
  - Central sealed IP66 brushed-aluminum **500 Hz Active Tip-Tilt Optical Bench** housing the water-cooled copper adaptive steering mirror, armored yellow `QBH` fiber-optic laser coupler, and rotary umbilical swivel manifold.
  - Raised carbon-fiber mast with a gleaming **Leica AT960 360° glass corner-cube laser-tracker retroreflector prism** + dual ultrasonic wind anemometer.
- **Twin `RockHead-4B` Multi-Physics Toolheads (`318 × 278 × 195 mm` each, mounted under keel at `X = ±0.65 m, Y = 0, Z = 2.48 .. 3.00 m`)**:
  - Give these hero-level mechanical detail! Each unit has:
    - CNC-machined **bare OFHC copper** water-cooled `20 kW` folded-mirror laser nozzle with braided PTFE cooling lines and positive-pressure `N₂` air-knife manifold (`44 mm` 4-window rotary quartz cassette drum visible on the side).
    - Front copper-and-aluminum **`2.45 GHz` dual-use Microwave + GPR horn antenna** (`WR-340` brass waveguide flange) aimed down at the melt zone.
    - Rear thermally-isolated stainless **IR annealing trim lamp module** separated from the RF horn by a slotted aluminum choke wall.
    - Side-mounted **4-sheet diamond-cooled BNA Terahertz crack-scanner pod** with gold-plated automatic thermal shutter and small sapphire THz lens.
    - Quick-detach **`1,400-bar` Maraging-300 opposed twin-feather pull-wedge rock splitter** parked on one head's hydraulic rail.
    - Subtle volumetric atmospheric scatter showing the focused `1030 nm` (faint dusty-air shimmer, NOT a cartoonish solid sci-fi lightsaber beam — real `1030 nm` NIR is invisible except for glowing airborne basalt dust sparks and bright orange plasma/incandescence where it strikes rock!).
- **Localized Floating `3.6 × 3.6 × 0.85 m` Aluminized-Aramid `OD 8+` / `60 dB` Drop-Skirt (`Z = 2.30 .. 3.15 m`)**:
  - Hangs from a lightweight aluminum perimeter rail around the keel, hovering `100 mm` above the active basalt wall.
  - Wrinkled, quilted **metallic-silver aluminized aramid / Kevlar welding fabric** with stitched brass grommets, black high-temp Velcro seams, laser-hazard yellow/black warning tape stripes (`CLASS 4 LASER — 1030 nm — OD 8+`), and the **front South panel partially rolled/retracted upward** so the camera clearly sees the glowing `1,250 °C` basalt melt pool and twin copper `RockHead-4B` heads operating inside!

---

## 5. DEDICATED 5-TON BLONDIN SKYLINE HOIST & RIDGE GROUND UTILITY TRAILER

- **Dedicated `28 mm` IWRC Galvanized Steel Blondin Skyline (`FoS = 4.00`)**:
  - Spans diagonally from `SW` pylon peak `(-20, -20, 17.2 m)` to `NE` pylon peak `(+20, +20, 17.2 m)` with a realistic `2.4 m` catenary droop (`Z_mid = 14.8 m`, completely clear above the CoGiRo cables).
  - At `(+8.8, +8.8, 15.2 m)`, place a heavy industrial yellow **wheeled Blondin skyline carriage trolley** suspending a vertical steel hoist cable, yellow steel lifting spreader beam, and steel stone-clamp tongs lowering a freshly laser-cut **`725 kg` rectangular dark basalt monolith (`1.05 × 0.55 × 0.70 m`)** at `Z = 5.0 m` toward the house!
- **Ridge-Parked Ground Power & Utility Trailer (`X = -27.5, Y = +4.0, Z = +2.0 m`)**:
  - Rugged matte olive/industrial-slate `8.4 × 3.2 × 2.6 m` off-road ISO container skid trailer on heavy outrigger jacks, featuring:
    - `160 kVA` diesel-hybrid generator louvered intake grilles + stainless vertical muffler exhaust stack + `50 kWh` LFP battery cabinet.
    - Dual-fan industrial water-chiller radiator unit on the roof (`20 kW` fiber laser + `10 kW` MW cooling).
    - Horizontal **`350 °C` stainless rotary basalt-powder pre-dryer drum** with hopper feed screw and `1,400-bar` UHP hydraulic pump skid.
    - `8.4 m` tall lattice **festoon support mast** rising from the trailer corner (`Z = 2.0 .. 12.8 m`).
- **Overhead Blondin Festoon Umbilical Line**:
  - A dedicated overhead messenger wire arching cleanly from the trailer mast (`-26.3, +4.0, 12.8 m`) across to above the platform (`0, 0, 10.0 m`) with wheeled yellow festoon cable trolleys carrying the looped black armored bundle (`QBH` laser fiber, `WR-340` coax, glycol chiller hoses, grounded 316L stainless basalt-powder flex hose, `N₂` gas line), dropping a neat `3.5 m` vertical service loop straight down into the center top swivel of the suspended platform.

---

## 6. PBR MATERIALS, LIGHTING, ATMOSPHERE & CAMERA COMPOSITION (CYCLES)

- **Render Engine**: Blender **Cycles** (GPU/CPU denoised, Filmic / AgX color management, `256–512` samples, `3840 × 2160` 4K).
- **Lighting**: Dramatic **late-afternoon alpine golden-hour sunlight** (`Nishita` physical sky texture, sun elevation `18°`, azimuth cutting across the basalt cliffs to throw crisp long canyon shadows and rim-light the silver Dyneema cables and orange A-frame pylons), balanced with cool blue high-altitude sky fill and warm realistic **`1,520 K` orange-amber blackbody glow** radiating upward from the `1,250 °C` basalt melt pool under the drop-skirt!
- **Atmosphere**: Ultra-subtle volumetric alpine mist/rock dust (`Principled Volume`, density `0.0018`, anisotropy `0.65`) so golden sunbeams catch faint mineral dust around the active laser work zone without washing out contrast.
- **Output 3 Camera Angles** (set up all 3 cameras in the scene and render Camera 1 as the hero shot):
  1. **Camera 1 (Hero Establishing Shot — `35 mm` lens)**: Elevated `3/4` canyon overlook at `(-24, -29, 13.5 m)` aimed at `(0, 0, 5.5 m)` showing all 4 orange back-stayed A-frame pylons, the gleaming crossed chiral Dyneema cable web, the Blondin skyline hoisting a basalt block, the ridge trailer + overhead festoon, and the hovering platform casting warm orange melt-glow onto the rising basalt house walls!
  2. **Camera 2 (Hero Engineering Close-Up — `50 mm` lens, shallow DoF `f/2.8`)**: Tight `3/4` low-angle shot at `(-4.8, -5.8, 3.1 m)` aimed at `(0, 0, 2.7 m)` peering right under the raised front edge of the quilted aluminized-aramid drop-skirt to showcase the twin copper `RockHead-4B` units, BNA THz pod, glowing `1,250 °C` sintered basalt bead, gypsum-sleeved basalt rebar, and twin-clevis Dyneema shackles!
  3. **Camera 3 (Technical Top-Down Plan — `28 mm` orthographic/high-altitude drone)**: `(0, -4, 48 m)` looking straight down to clearly demonstrate the chiral non-intersecting CoGiRo cable geometry and `40 × 40 m` mountain footprint.

### DELIVERABLE
Write a **complete, clean, self-contained, zero-placeholder Python (`bpy`) script** that builds every component procedurally with real bevels, bolts, cables, textures, shaders, lights, and cameras, saves `RockSky40_Rev2_HyperReal.blend`, and renders all 3 views cleanly (plus optional `.glb`/`.stl` export). Do not omit details or use `pass` / `# TODO` stubs.
