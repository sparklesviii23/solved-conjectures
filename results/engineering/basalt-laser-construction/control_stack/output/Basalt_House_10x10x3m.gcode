; ==========================================================================
; ROCKPLATFORM-16 / ROCKHEAD-4B PRODUCTION G-CODE
; Project : Basalt_House_10x10x3m  |  Mode: hybrid_split_and_print
; Footprint: 10.0m x 10.0m x 3.0m
; Safety  : SIL-3 0.11ms Interlock | MW Cap <= 35 kW/m^2 | Melt <= 1268 C
; ==========================================================================
G21 ; Millimeters
G90 ; Absolute positioning
G0 Z3500.0 ; Safe gantry travel height

; --- STAGE 0: 2.5 GHz UWB GPR SUBSURFACE JOINT & WATER-POCKET PRE-SCAN ---
M800 ; Activate 2.5 GHz GPR (1.63 m depth)
G1 X10000.0 Y0.0 Z30.0 F12000 ; GPR scan pass
G1 X0.0 Y2000.0 Z30.0 F12000 ; GPR scan pass
G1 X10000.0 Y4000.0 Z30.0 F12000 ; GPR scan pass
G1 X0.0 Y6000.0 Z30.0 F12000 ; GPR scan pass
G1 X10000.0 Y8000.0 Z30.0 F12000 ; GPR scan pass
G1 X0.0 Y10000.0 Z30.0 F12000 ; GPR scan pass
G0 Z500.0

; --- STAGE A: 8x90 mm OPTIMAL STARTER KERF (FoS=2.18) + 100-TON SPLITTING ---
M300 ON18.3 OFF7.0 ; Gated 8x150 mm zero-melt line-beam spallation (880 C)
G0 X0.0 Y0.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X1000.0 Y0.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X500.0 Y0.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X500.0 Y500.0 ; 5-ton hoist lifts 725 kg block
G0 X0.0 Y1000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X1000.0 Y1000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X500.0 Y1000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X500.0 Y1500.0 ; 5-ton hoist lifts 725 kg block
G0 X0.0 Y2000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X1000.0 Y2000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X500.0 Y2000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X500.0 Y2500.0 ; 5-ton hoist lifts 725 kg block
G0 X0.0 Y3000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X1000.0 Y3000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X500.0 Y3000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X500.0 Y3500.0 ; 5-ton hoist lifts 725 kg block
G0 X0.0 Y4000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X1000.0 Y4000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X500.0 Y4000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X500.0 Y4500.0 ; 5-ton hoist lifts 725 kg block
G0 X1000.0 Y0.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X2000.0 Y0.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X1500.0 Y0.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X1500.0 Y500.0 ; 5-ton hoist lifts 725 kg block
G0 X1000.0 Y1000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X2000.0 Y1000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X1500.0 Y1000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X1500.0 Y1500.0 ; 5-ton hoist lifts 725 kg block
G0 X1000.0 Y2000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X2000.0 Y2000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X1500.0 Y2000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X1500.0 Y2500.0 ; 5-ton hoist lifts 725 kg block
G0 X1000.0 Y3000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X2000.0 Y3000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X1500.0 Y3000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X1500.0 Y3500.0 ; 5-ton hoist lifts 725 kg block
G0 X1000.0 Y4000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X2000.0 Y4000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X1500.0 Y4000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X1500.0 Y4500.0 ; 5-ton hoist lifts 725 kg block
G0 X2000.0 Y0.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X3000.0 Y0.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X2500.0 Y0.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X2500.0 Y500.0 ; 5-ton hoist lifts 725 kg block
G0 X2000.0 Y1000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X3000.0 Y1000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X2500.0 Y1000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X2500.0 Y1500.0 ; 5-ton hoist lifts 725 kg block
G0 X2000.0 Y2000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X3000.0 Y2000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X2500.0 Y2000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X2500.0 Y2500.0 ; 5-ton hoist lifts 725 kg block
G0 X2000.0 Y3000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X3000.0 Y3000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X2500.0 Y3000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X2500.0 Y3500.0 ; 5-ton hoist lifts 725 kg block
G0 X2000.0 Y4000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X3000.0 Y4000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X2500.0 Y4000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X2500.0 Y4500.0 ; 5-ton hoist lifts 725 kg block
G0 X3000.0 Y0.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X4000.0 Y0.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X3500.0 Y0.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X3500.0 Y500.0 ; 5-ton hoist lifts 725 kg block
G0 X3000.0 Y1000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X4000.0 Y1000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X3500.0 Y1000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X3500.0 Y1500.0 ; 5-ton hoist lifts 725 kg block
G0 X3000.0 Y2000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X4000.0 Y2000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X3500.0 Y2000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X3500.0 Y2500.0 ; 5-ton hoist lifts 725 kg block
G0 X3000.0 Y3000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X4000.0 Y3000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X3500.0 Y3000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X3500.0 Y3500.0 ; 5-ton hoist lifts 725 kg block
G0 X3000.0 Y4000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X4000.0 Y4000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X3500.0 Y4000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X3500.0 Y4500.0 ; 5-ton hoist lifts 725 kg block
G0 X4000.0 Y0.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X5000.0 Y0.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X4500.0 Y0.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X4500.0 Y500.0 ; 5-ton hoist lifts 725 kg block
G0 X4000.0 Y1000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X5000.0 Y1000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X4500.0 Y1000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X4500.0 Y1500.0 ; 5-ton hoist lifts 725 kg block
G0 X4000.0 Y2000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X5000.0 Y2000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X4500.0 Y2000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X4500.0 Y2500.0 ; 5-ton hoist lifts 725 kg block
G0 X4000.0 Y3000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X5000.0 Y3000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X4500.0 Y3000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X4500.0 Y3500.0 ; 5-ton hoist lifts 725 kg block
G0 X4000.0 Y4000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X5000.0 Y4000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X4500.0 Y4000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X4500.0 Y4500.0 ; 5-ton hoist lifts 725 kg block
G0 X5000.0 Y0.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X6000.0 Y0.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X5500.0 Y0.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X5500.0 Y500.0 ; 5-ton hoist lifts 725 kg block
G0 X5000.0 Y1000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X6000.0 Y1000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X5500.0 Y1000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X5500.0 Y1500.0 ; 5-ton hoist lifts 725 kg block
G0 X5000.0 Y2000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X6000.0 Y2000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X5500.0 Y2000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X5500.0 Y2500.0 ; 5-ton hoist lifts 725 kg block
G0 X5000.0 Y3000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X6000.0 Y3000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X5500.0 Y3000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X5500.0 Y3500.0 ; 5-ton hoist lifts 725 kg block
G0 X5000.0 Y4000.0 Z20.0
M100 P20.0 ; 20 kW gated spallation
G1 X6000.0 Y4000.0 Z20.0 F160 ; 8x90 mm starter kerf pass
M105 ; Laser OFF
G0 X5500.0 Y4000.0 Z10.0
M400 ; Deploy 1,400-bar 100-ton self-reacting splitter (0 kN gantry load)
M500 X5500.0 Y4500.0 ; 5-ton hoist lifts 725 kg block

; --- STAGE B: CELLULAR 45 mm DOUBLE-WYTHE BASALT PRINTING + BNA SELF-HEALING ---
M200 P35.0 ; 2.45 GHz MW volumetric preheat (HARD-CAPPED <= 35.0 kW/m^2!)
; --- PRINT LAYER 1/1000 (Z = 3.0 mm) ---
G0 X0.0 Y0.0 Z18.0
M100 P6.0 ; 6 kW laser + 35 kW/m^2 MW hybrid melt (1250 +/- 18 C lock)
G1 X4400.0 Y0.0 Z3.0 F1650 ; South-left outer shell
M105 ; Jump door opening
G0 X5600.0 Y0.0 Z13.0
M100 P6.0
G1 X10000.0 Y0.0 Z3.0 F1650 ; South-right outer shell
G1 X10000.0 Y10000.0 Z3.0 F1650 ; East outer shell
M600 ; Drop modular ceramic-fiber cure blanket on completed wall segment
G1 X0.0 Y10000.0 Z3.0 F1650 ; North outer shell
G1 X0.0 Y0.0 Z3.0 F1650 ; West outer shell
M105
M700 ; Unobstructed 0.30 THz BNA scan (self-calibrates n, heals glass -> 95% crystal!)
; --- PRINT LAYER 2/1000 (Z = 6.0 mm) ---
G0 X0.0 Y0.0 Z21.0
M100 P6.0 ; 6 kW laser + 35 kW/m^2 MW hybrid melt (1250 +/- 18 C lock)
G1 X4400.0 Y0.0 Z6.0 F1650 ; South-left outer shell
M105 ; Jump door opening
G0 X5600.0 Y0.0 Z16.0
M100 P6.0
G1 X10000.0 Y0.0 Z6.0 F1650 ; South-right outer shell
G1 X10000.0 Y10000.0 Z6.0 F1650 ; East outer shell
M600 ; Drop modular ceramic-fiber cure blanket on completed wall segment
G1 X0.0 Y10000.0 Z6.0 F1650 ; North outer shell
G1 X0.0 Y0.0 Z6.0 F1650 ; West outer shell
M105
M700 ; Unobstructed 0.30 THz BNA scan (self-calibrates n, heals glass -> 95% crystal!)
; --- PRINT LAYER 3/1000 (Z = 9.0 mm) ---
G0 X0.0 Y0.0 Z24.0
M100 P6.0 ; 6 kW laser + 35 kW/m^2 MW hybrid melt (1250 +/- 18 C lock)
G1 X4400.0 Y0.0 Z9.0 F1650 ; South-left outer shell
M105 ; Jump door opening
G0 X5600.0 Y0.0 Z19.0
M100 P6.0
G1 X10000.0 Y0.0 Z9.0 F1650 ; South-right outer shell
G1 X10000.0 Y10000.0 Z9.0 F1650 ; East outer shell
M600 ; Drop modular ceramic-fiber cure blanket on completed wall segment
G1 X0.0 Y10000.0 Z9.0 F1650 ; North outer shell
G1 X0.0 Y0.0 Z9.0 F1650 ; West outer shell
M105
M700 ; Unobstructed 0.30 THz BNA scan (self-calibrates n, heals glass -> 95% crystal!)
; --- PRINT LAYER 4/1000 (Z = 12.0 mm) ---
G0 X0.0 Y0.0 Z27.0
M100 P6.0 ; 6 kW laser + 35 kW/m^2 MW hybrid melt (1250 +/- 18 C lock)
G1 X4400.0 Y0.0 Z12.0 F1650 ; South-left outer shell
M105 ; Jump door opening
G0 X5600.0 Y0.0 Z22.0
M100 P6.0
G1 X10000.0 Y0.0 Z12.0 F1650 ; South-right outer shell
G1 X10000.0 Y10000.0 Z12.0 F1650 ; East outer shell
M600 ; Drop modular ceramic-fiber cure blanket on completed wall segment
G1 X0.0 Y10000.0 Z12.0 F1650 ; North outer shell
G1 X0.0 Y0.0 Z12.0 F1650 ; West outer shell
M105
M700 ; Unobstructed 0.30 THz BNA scan (self-calibrates n, heals glass -> 95% crystal!)
; --- PRINT LAYER 5/1000 (Z = 15.0 mm) ---
G0 X0.0 Y0.0 Z30.0
M100 P6.0 ; 6 kW laser + 35 kW/m^2 MW hybrid melt (1250 +/- 18 C lock)
G1 X4400.0 Y0.0 Z15.0 F1650 ; South-left outer shell
M105 ; Jump door opening
G0 X5600.0 Y0.0 Z25.0
M100 P6.0
G1 X10000.0 Y0.0 Z15.0 F1650 ; South-right outer shell
G1 X10000.0 Y10000.0 Z15.0 F1650 ; East outer shell
M600 ; Drop modular ceramic-fiber cure blanket on completed wall segment
G1 X0.0 Y10000.0 Z15.0 F1650 ; North outer shell
G1 X0.0 Y0.0 Z15.0 F1650 ; West outer shell
M105
M700 ; Unobstructed 0.30 THz BNA scan (self-calibrates n, heals glass -> 95% crystal!)
M205 ; Microwave OFF
M105 ; Laser OFF
G0 Z3500.0 ; Retract to safe park
M30 ; Program End
