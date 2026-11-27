import ParsimonyDistance
import PairedPaths

namespace FrequencyBound
open ExactScore CommonTaxa ConvexAdjacency ParsimonyDistance

private def uniform (z : σ) : (t : Tree σ) → Extension t
  | .leaf x => .leaf x
  | .fork l r => .fork z (uniform z l) (uniform z r)

private theorem uniformCost [DecidableEq σ] (t : Tree σ) (z : σ) :
    costAt (uniform z t) z + ((leaves t).count z : Int) = (leaves t).length := by
  induction t with
  | leaf x => by_cases h : x=z <;> simp [uniform,leaves,costAt,bit,h]
  | fork l r il ir =>
    simp only [uniform,costAt,leaves,List.count_append,List.length_append,Int.natCast_add]
    simp [bit] at *; omega

theorem scoreCeiling [DecidableEq σ] (t : Tree σ) (z : σ) :
    (fitch t).score + ((leaves t).count z : Int) ≤ (leaves t).length := by
  have h := (exactMessage t z).1 (uniform z t)
  have eq := uniformCost t z
  unfold msg bit at h
  split at h <;> omega

def colors (t : XTree X) (a : Used X) := (leaves (rooted t)).map a.c

private theorem colorsPerm (t u : XTree X) (a : Used X) : (colors t a).Perm (colors u a) :=
  (List.perm_ext_iff_of_nodup t.once u.once |>.mpr
    (fun x => ⟨fun _ => u.allTaxa x,fun _ => t.allTaxa x⟩)).map _

private theorem lower (t : XTree X) (a : Used X) : (a.names.length : Int)-1 ≤ lengthOn t a.c := by
  classical
  apply stateLower _ _ a.distinct
  rw [mappedLeaves]
  intro y _
  obtain ⟨x,rfl⟩ := a.onto y
  exact List.mem_map.mpr ⟨x,t.allTaxa x,rfl⟩

theorem gapCeiling (t u : XTree X) (a : Used X) [DecidableEq a.S] (z : a.S) :
    (gap t u a : Int) + a.names.length - 1 + (colors t a).count z ≤ (colors t a).length := by
  have ceil (v : XTree X) := scoreCeiling ((rooted v).map a.c) z
  have ct := ceil t
  have cu := ceil u
  rw [mappedLeaves] at ct cu
  change lengthOn t a.c + ((colors t a).count z : Int) ≤ (colors t a).length at ct
  change lengthOn u a.c + ((colors u a).count z : Int) ≤ (colors u a).length at cu
  have perm := colorsPerm t u a
  rw [←perm.length_eq,←perm.count_eq z] at cu
  have lt := lower t a
  have lu := lower u a
  unfold gap
  omega

-- If the gap is positive, the larger score cannot come from a character
-- whose every state occurs just once.
theorem leafFloor (t u : XTree X) (a : Used X) (positive : 0 < gap t u a) :
    gap t u a + a.names.length + 1 ≤ (leaves (rooted t)).length := by
  classical
  have enough : ∃ z, 2 ≤ (colors t a).count z := by
    apply Classical.byContradiction
    intro missing
    have nd : (colors t a).Nodup := List.nodup_iff_count.mpr (fun z => by
      by_cases h : 2 ≤ (colors t a).count z
      · exact False.elim (missing ⟨z,h⟩)
      · omega)
    have len := nd.length_le_of_subset (l₂ := a.names) (fun x _ => a.full x)
    obtain ⟨x,_⟩ := ExactScore.active_exists (rooted t)
    let z := a.c x
    have mem : z ∈ colors t a := List.mem_map.mpr ⟨x,t.allTaxa x,rfl⟩
    have one := nd.count_of_mem mem
    have bound := gapCeiling t u a z
    omega
  obtain ⟨z,hz⟩ := enough
  have bound := gapCeiling t u a z
  simp only [colors,List.length_map] at bound hz
  omega

theorem sharpStateLeafFloor (t u : XTree X) (a : Used X) (k : Nat)
    (positive : 0 < k) (gapEq : gap t u a = k) (states : a.names.length = k+1) :
    2*k+2 ≤ (leaves (rooted t)).length := by
  have bound := leafFloor t u a (by omega)
  omega

private theorem lengthByCounts [DecidableEq α] (xs ys : List α)
    (le : ∀ z, xs.count z ≤ ys.count z) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have hx := le x
    simp only [List.count_cons_self] at hx
    have mem := List.count_pos_iff.mp (by omega : 0 < ys.count x)
    have sub (z : α) : xs.count z ≤ (ys.erase x).count z := by
      by_cases eq : z=x
      · subst z; simp; omega
      · simpa [List.count_erase_of_ne eq, List.count_cons_of_ne (Ne.symm eq)] using le z
    have len := ih (ys.erase x) sub
    rw [List.length_erase_of_mem mem] at len
    have pos := List.length_pos_of_mem mem
    simp; omega

theorem equalityProfile (t u : XTree X) (a : Used X) [DecidableEq a.S] (k : Nat)
    (gapEq : gap t u a = k) (states : a.names.length = k+1)
    (leavesEq : (leaves (rooted t)).length = 2*k+2) :
    ∀ z, (colors t a).count z = 2 := by
  have n : (colors t a).length = 2*k+2 := by simpa [colors] using leavesEq
  have bound (z : a.S) : (colors t a).count z ≤ 2 := by
    have h := gapCeiling t u a z
    omega
  let twice := a.names ++ a.names
  have two (z : a.S) : twice.count z = 2 := by
    simp [twice,a.distinct.count_of_mem (a.full z)]
  intro z
  have hi := bound z
  by_cases eq : (colors t a).count z = 2
  · exact eq
  · have sub (w : a.S) : (colors t a).count w ≤ (twice.erase z).count w := by
      by_cases same : w=z
      · subst w; simp [two]; omega
      · rw [List.count_erase_of_ne same,two]; exact bound w
    have len := lengthByCounts _ _ sub
    have mem : z ∈ twice := by simp [twice,a.full]
    rw [List.length_erase_of_mem mem] at len
    simp only [twice,List.length_append] at len
    omega

def maximumPacking (v : XTree X) (a : Used X) (m : Int) : Prop :=
  PairedPaths.Packing ((rooted v).map a.c) none m ∧
    ∀ j, PairedPaths.Packing ((rooted v).map a.c) none j → j ≤ m

theorem boundaryPacking (t u : XTree X) (a : Used X) [DecidableEq a.S] (k : Nat)
    (states : a.names.length = k+1) (n : (leaves (rooted t)).length = 2*k+2) :
    gap t u a = k ↔ (∀ z, (colors t a).count z = 2) ∧
      ((maximumPacking t a (k+1) ∧ maximumPacking u a 1) ∨
       (maximumPacking t a 1 ∧ maximumPacking u a (k+1))) := by
  have perm := colorsPerm t u a
  have nt : (colors t a).length = 2*k+2 := by simpa [colors] using n
  have nu := perm.length_eq.symm.trans nt
  have cert (v : XTree X) (nv : (colors v a).length = 2*k+2)
      (two : ∀ z, (colors v a).count z = 2) :
      ∃ m, maximumPacking v a m ∧ lengthOn v a.c = 2*(k : Int)+1-m ∧
        1 ≤ m ∧ m ≤ (k : Int)+1 := by
    let tree := (rooted v).map a.c
    have eqL : leaves tree = colors v a := mappedLeaves _ _
    obtain ⟨m,hp,hm,hs⟩ := PairedPaths.exactPacking tree (fun z => by rw [eqL,two]; decide)
    change lengthOn v a.c = _ at hs
    obtain ⟨x,_⟩ := active_exists (rooted v)
    have top := scoreCeiling tree (a.c x)
    change lengthOn v a.c + _ ≤ _ at top
    rw [eqL,two,nv] at top
    rw [eqL,nv] at hs
    have bottom := lower v a
    exact ⟨m,⟨hp,hm⟩,by omega,by omega,by omega⟩
  have unique {v : XTree X} {m j : Int} (p : maximumPacking v a m)
      (q : maximumPacking v a j) : m = j := Int.le_antisymm (q.2 _ p.1) (p.2 _ q.1)
  constructor
  · intro hg
    have dt := equalityProfile t u a k hg states n
    obtain ⟨i,pi,si,bi,ti⟩ := cert t nt dt
    obtain ⟨j,pj,sj,bj,tj⟩ := cert u nu (fun z => (perm.count_eq z).symm.trans (dt z))
    unfold gap at hg
    refine ⟨dt,?_⟩
    by_cases h : i ≤ j
    · right
      have hi : i = 1 := by omega
      have hj : j = (k : Int)+1 := by omega
      exact ⟨hi ▸ pi,hj ▸ pj⟩
    · left
      have hi : i = (k : Int)+1 := by omega
      have hj : j = 1 := by omega
      exact ⟨hi ▸ pi,hj ▸ pj⟩
  · rintro ⟨dt,h⟩
    obtain ⟨i,pi,si,_,_⟩ := cert t nt dt
    obtain ⟨j,pj,sj,_,_⟩ := cert u nu (fun z => (perm.count_eq z).symm.trans (dt z))
    unfold gap
    rcases h with ⟨pt,pu⟩ | ⟨pt,pu⟩ <;>
      have := unique pi pt <;> have := unique pj pu <;> omega

end FrequencyBound
