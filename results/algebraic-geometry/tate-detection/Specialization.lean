import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.NormNum

/-! A class invisible to the original two plane tests. The inputs are the
    intersection numbers on the sextic, justified in Specialization.md. -/
namespace TateBridge.Specialization
open Module
variable {K V : Type*} [Field K] [CharZero K] [AddCommGroup V] [Module K V]

theorem third_plane (x y z : V) (p q r : Dual K V)
    (px : p x = 125) (py : p y = -1) (pz : p z = -25)
    (qx : q x = -1) (qy : q y = 125) (qz : q z = 5)
    (rx : r x = -25) (ry : r y = 5) (rz : r z = 125) :
    let t := (651 : K) • z + (130 : K) • x - (25 : K) • y
    p t = 0 ∧ q t = 0 ∧ r t = 78000 ∧ t ≠ 0 := by
  let t := (651 : K) • z + (130 : K) • x - (25 : K) • y
  have hr : r t = 78000 := by norm_num [t, rx, ry, rz]
  refine ⟨by norm_num [px, py, pz], by norm_num [qx, qy, qz], hr, ?_⟩
  intro h
  change t = 0 at h
  rw [h, map_zero] at hr
  norm_num at hr

#print axioms third_plane
end TateBridge.Specialization
