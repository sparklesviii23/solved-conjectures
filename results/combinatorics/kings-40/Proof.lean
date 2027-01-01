import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace Kings

abbrev Ledger := List (Nat × Nat)

def agrees (x : Nat) : Ledger → Bool
  | [] => true
  | (p,v) :: ps => (x % p == v) && agrees x ps

def span : Ledger → Nat
  | [] => 1
  | (p,_) :: ps => Nat.lcm p (span ps)

theorem span_divides {x y : Nat} {ps : Ledger}
    (hx : agrees x ps = true) (hy : agrees y ps = true) :
    span ps ∣ x - y := by
  induction ps with
  | nil => exact Nat.one_dvd _
  | cons pair ps ih =>
    rcases pair with ⟨p,v⟩
    simp only [agrees, Bool.and_eq_true, beq_iff_eq] at hx hy
    exact Nat.lcm_dvd
      (Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq (hx.1.trans hy.1.symm)))
      (ih hx.2 hy.2)

theorem unique {x y top : Nat} {ps : Ledger} (hx : x ≤ top)
    (rx : agrees x ps = true) (hy : y ≤ top) (ry : agrees y ps = true)
    (large : top < span ps) : x = y := by
  have a := Nat.eq_zero_of_dvd_of_lt (span_divides rx ry) (by omega)
  have b := Nat.eq_zero_of_dvd_of_lt (span_divides ry rx) (by omega)
  omega

set_option maxHeartbeats 2000000
set_option maxRecDepth 8192

def kingsResidues : Ledger := [
  (2147483647, 741315332),
  (2147483629, 212639023),
  (2147483587, 1672214580),
  (2147483579, 1599492986),
  (2147483563, 1378525862),
  (2147483549, 152829791),
  (2147483543, 497404524),
  (2147483497, 1416769685),
  (2147483489, 1164424449),
  (2147483477, 133553190),
  (2147483423, 1467811998),
  (2147483399, 921675198),
  (2147483353, 1324892360),
  (2147483323, 2086989439),
  (2147483269, 1612268998),
  (2147483249, 1541606229),
  (2147483237, 1861268208),
  (2147483179, 574899092),
  (2147483171, 1134566817),
  (2147483137, 2125175589),
  (2147483123, 984386016),
  (2147483077, 639992194),
  (2147483069, 1399701765),
  (2147483059, 969600718)]

def kingsCount : Nat :=
  281551447628418811665435134416086079414506296673213401807228597700574264992380448706201419415700834809108397206693312483554790762010663540353128326208756635718751507396133055300189529623524016997022900388975382

theorem kingsUnique (x : Nat) (bound : x ≤ 1343803011887706480603960283931607413550444520264567966 ^ 4)
    (check : agrees x kingsResidues = true) : x = kingsCount :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)


def earlierResidues : Ledger := [
  (2147483647, 598615054),
  (2147483629, 1124594601),
  (2147483587, 751663606),
  (2147483579, 652272901),
  (2147483563, 119238097),
  (2147483549, 1225232106),
  (2147483543, 1306322994),
  (2147483497, 1129577412),
  (2147483489, 1822226552),
  (2147483477, 71373297),
  (2147483423, 1852361700),
  (2147483399, 119999358),
  (2147483353, 1741937055),
  (2147483323, 1205944888),
  (2147483269, 1077116156),
  (2147483249, 53041891),
  (2147483237, 2017953757),
  (2147483179, 732633837),
  (2147483171, 1926424413),
  (2147483137, 1815789157),
  (2147483123, 1235912441),
  (2147483077, 2071812656)]

def earlierCount : Nat :=
  1787682122474681888461357035887343433445383748465035449672598599890324002459029135915807312533077247949992657290340935036703127437555617743990714224477910126679099273729884402929768487852563

theorem earlierUnique (x : Nat) (bound : x ≤ 2828666409761525144479321812416686372452599495255435 ^ 3 * 399575867664829815209220932118578990970851)
    (check : agrees x earlierResidues = true) : x = earlierCount :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

def conflictingEntry : Nat :=
  1787377017772083696364759220875296318240141373364938880579460490964674568060124242010562910958713299595156373833804811243046354038613956027350288297065093730246386339284349042836177429342269

theorem conflictingEntryFails : agrees conflictingEntry earlierResidues = false := by
  decide +kernel

end Kings

#print axioms Kings.kingsUnique
#print axioms Kings.earlierUnique
#print axioms Kings.conflictingEntryFails
