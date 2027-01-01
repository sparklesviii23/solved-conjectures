import Std

/- The unsigned Stirling functional is defined by the cycle insertion rule.
   All estimates are in natural numbers, without numerical approximations. -/
namespace PolyCauchy

def fact : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fact n

def cycles : Nat → (Nat → Nat) → Nat
 | 0, f => f 0
 | n+1, f => n * cycles n f + cycles n (fun i => f (i+1))

def entry (m k : Nat) := cycles m (fun i => (i+1)^k)

def tail : Nat → Nat → Nat
 | 0, k => entry 0 k
 | m+1, k => entry (m+1) k + tail m (k+1)

def diagonal (n : Nat) := tail n 0

theorem mono (n : Nat) (f g : Nat → Nat)
    (h : ∀ i, i ≤ n → f i ≤ g i) : cycles n f ≤ cycles n g := by
  induction n generalizing f g with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ n ih =>
    rw [cycles, cycles]
    exact Nat.add_le_add (Nat.mul_le_mul_left n (ih f g (by intros; apply h; omega)))
      (ih _ _ (by intro i hi; exact h (i+1) (by omega)))

theorem linear (n a b : Nat) (f g : Nat → Nat) :
    cycles n (fun i => a*f i + b*g i) = a*cycles n f + b*cycles n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    rw [cycles, ih, ih (fun i => f (i+1)) (fun i => g (i+1)), cycles.eq_2 f n,
      cycles.eq_2 g n]
    grind

theorem scale (n a : Nat) (f : Nat → Nat) :
    cycles n (fun i => a*f i) = a*cycles n f := by
  simpa using linear n a 0 f f

theorem total (n : Nat) : cycles n (fun _ => 1) = fact n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [cycles, ih, fact]; grind

theorem firstColumn (n : Nat) : entry n 0 = fact n := by
  simp [entry, total]

theorem doubled (n : Nat) : cycles n (fun i => 2^i) = fact (n+1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [cycles, ih]
    have h : (fun i : Nat => 2^(i+1)) = (fun i : Nat => 2*2^i) := by
      funext i; simp [Nat.pow_succ, Nat.mul_comm]
    rw [h, scale, ih, fact.eq_2 (n+1)]; grind

theorem cube (i : Nat) : (i+1)^3 ≤ 8*2^i := by
  induction i with
  | zero => decide
  | succ i ih =>
    match i with
    | 0 | 1 | 2 => decide
    | j+3 =>
      rw [Nat.pow_succ 2]
      have h : (j+3+1+1)^3 + (j^3+9*j^2+21*j+3) = 2*(j+3+1)^3 := by grind
      omega

theorem third (m : Nat) : entry m 3 ≤ 8*fact (m+1) := by
  unfold entry
  rw [← doubled, ← scale]
  exact mono m _ _ (fun i _ => cube i)

theorem second (m : Nat) : entry m 2 ≤ 8*fact (m+1) := by
  apply Nat.le_trans _ (third m)
  exact mono m _ _ (fun i _ => Nat.pow_le_pow_right (by omega) (by decide))

theorem first (m t : Nat) : t*entry m 1 ≤ t^2*fact m + 8*fact (m+1) := by
  unfold entry
  rw [← scale, ← total, ← doubled, ← linear]
  apply mono
  intro i _
  simp only [Nat.pow_one, Nat.mul_one]
  by_cases h : i+1 ≤ t
  · have := Nat.mul_le_mul_left t h
    rw [Nat.pow_two]; omega
  · have h' := Nat.mul_le_mul_right (i+1) (show t ≤ i+1 by omega)
    have h'' : (i+1)^2 ≤ (i+1)^3 := Nat.pow_le_pow_right (by omega) (by decide)
    have hc := cube i
    rw [Nat.pow_two] at h''
    omega

theorem cap (m d : Nat) : entry m (d+3) ≤ 8*fact (m+d+1) := by
  induction d with
  | zero => exact third m
  | succ d ih =>
    calc
      _ ≤ (m+d+2)*entry m (d+3) := by
        unfold entry
        rw [← scale]
        apply mono
        intro i hi
        rw [Nat.pow_succ, Nat.mul_comm]
        exact Nat.mul_le_mul_right _ (by omega)
      _ ≤ (m+d+2)*(8*fact (m+d+1)) := Nat.mul_le_mul_left _ ih
      _ = 8*fact (m+d.succ+1) := by rw [fact.eq_2 (m+d.succ)]; grind

theorem tailBound (m d : Nat) : tail m (d+3) ≤ (m+1)*(8*fact (m+d+1)) := by
  induction m generalizing d with
  | zero => simpa [tail] using cap 0 d
  | succ m ih =>
    rw [tail]
    have h := Nat.add_le_add (cap (m+1) d) (ih (d+1))
    rw [show m+1+d+1 = m+(d+1)+1 by omega] at h ⊢
    rw [Nat.succ_mul, Nat.add_comm ((m+1)*_)]
    exact h


theorem remainder (r : Nat) :
    entry (r+1) 2 + tail r 3 ≤ 16*fact (r+2) := by
  have h := tailBound r 0
  have e : (r+1)*(8*fact (r+1)) ≤ 8*fact (r+2) := by
    rw [fact.eq_2 (r+1), Nat.mul_left_comm]
    exact Nat.mul_le_mul_left 8 (Nat.mul_le_mul_right _ (Nat.le_succ (r+1)))
  have f : tail r 3 ≤ 8*fact (r+2) := Nat.le_trans h e
  have g : entry (r+1) 2 ≤ 8*fact (r+2) := second (r+1)
  omega

theorem finiteBound (r t : Nat) :
    t*diagonal (r+3) ≤ (t+8)*fact (r+3) + (t^2+16*t)*fact (r+2) := by
  have he : diagonal (r+3) =
      fact (r+3) + (entry (r+2) 1 + (entry (r+1) 2 + tail r 3)) := by
    unfold diagonal; rw [tail, tail, tail, firstColumn]
  rw [he, Nat.mul_add, Nat.mul_add]
  have h := first (r+2) t
  have h' := Nat.mul_le_mul_left t (remainder r)
  calc
    _ ≤ t*fact (r+3) + ((t^2*fact (r+2)+8*fact (r+3)) + t*(16*fact (r+2))) :=
      Nat.add_le_add (Nat.le_refl _) (Nat.add_le_add h h')
    _ = _ := by grind

theorem quantitative (n s : Nat) (hs : 0 < s) (hn : 32*(s^2+s) ≤ n) :
    fact n ≤ diagonal n ∧ s*diagonal n ≤ (s+1)*fact n := by
  have hn3 : 3 ≤ n := by omega
  obtain ⟨r, hr⟩ : ∃ r, n = r+3 := ⟨n-3, by omega⟩
  subst n
  constructor
  · unfold diagonal
    rw [tail, firstColumn]
    exact Nat.le_add_right _ _
  · have c : (16*s)^2+16*(16*s) ≤ 8*(r+3) := by
      rw [show (16*s)^2+16*(16*s) = 8*(32*(s^2+s)) by grind]
      omega
    have d := Nat.mul_le_mul_right (fact (r+2)) c
    rw [Nat.mul_assoc 8, ← fact.eq_2 (r+2)] at d
    change ((16*s)^2+16*(16*s))*fact (r+2) ≤ 8*fact (r+3) at d
    have f := finiteBound r (16*s)
    rw [Nat.mul_assoc 16, Nat.add_mul, Nat.mul_assoc 16] at f
    rw [Nat.add_mul, Nat.one_mul]
    omega

#print axioms mono
#print axioms linear
#print axioms scale
#print axioms total
#print axioms firstColumn
#print axioms doubled
#print axioms cube
#print axioms third
#print axioms second
#print axioms first
#print axioms cap
#print axioms tailBound
#print axioms remainder
#print axioms finiteBound
#print axioms quantitative

end PolyCauchy
