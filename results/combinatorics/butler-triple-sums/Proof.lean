import Std

namespace Butler

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

/- A reflection sends i to c-i modulo n. Checking 0 and 1 is sufficient. -/
theorem freeAction (p : Nat → Nat) (n : Nat) (hn : 3 ≤ n)
    (inj : ∀ i j, i < n → j < n → p i = p j → i = j)
    (c : Nat) (hc : c < n) (atZero : p c = p 0) :
    c = 0 ∧ p ((c+n-1)%n) ≠ p 1 := by
  have h := inj c 0 hc (by omega) atZero
  subst c
  refine ⟨rfl, ?_⟩
  intro b
  rw [Nat.zero_add,Nat.mod_eq_of_lt (by omega)] at b
  have eq := inj (n-1) 1 (by omega) (by omega) b
  omega

def fourteen : List Nat := [25865596,20759019,17492486,12597271,9811836,6880010,
  5047209,3338141,2447890,1513301,920803,378996]
def fifteen : List Nat := [242420657, 202979782, 171198049, 129421712, 101629694, 74824200, 55927184, 38651674, 28663646, 19168921, 12847931, 7440022, 3086971]

theorem orbitCounts : fourteen.sum = 107052558 ∧
    28 * fourteen.sum = 2997471624 ∧ fifteen.sum = 1088260443 ∧
    30 * fifteen.sum = 32647813290 := by decide

end Butler

#print axioms Butler.freeAction
#print axioms Butler.orbitCounts
