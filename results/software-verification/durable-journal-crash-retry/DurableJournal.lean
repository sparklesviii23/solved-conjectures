import Init

namespace DurableJournal

inductive Event where
  | stage (key : Nat)
  | commit
  | crash
  | recover
  deriving DecidableEq

structure State where
  online : Bool
  pending : Option Nat
  durable : List Nat
  deriving DecidableEq

def boot : State := ⟨true, none, []⟩

def present (k : Nat) : List Nat → Bool
  | [] => false
  | x :: xs => (k == x) || present k xs

theorem present_iff (k : Nat) (xs : List Nat) : present k xs = true ↔ k ∈ xs := by
  induction xs with
  | nil => simp [present]
  | cons x xs ih => simp [present, ih]

def step (s : State) : Event → State
  | .stage k => if s.online then { s with pending := some k } else s
  | .crash => { s with online := false, pending := none }
  | .recover => { s with online := true, pending := none }
  | .commit =>
    if s.online then
      match s.pending with
      | none => s
      | some k =>
        if present k s.durable then { s with pending := none }
        else { s with pending := none, durable := k :: s.durable }
    else s

def run (s : State) (es : List Event) := es.foldl step s

def offlineClean (s : State) := s.online = false → s.pending = none

theorem step_nodup (s : State) (e : Event) (h : s.durable.Nodup) :
    (step s e).durable.Nodup := by
  cases e with
  | stage k => simp only [step]; split <;> exact h
  | crash => exact h
  | recover => exact h
  | commit =>
    simp only [step]
    split
    · split
      · exact h
      · split
        · exact h
        · rename_i hn
          exact List.nodup_cons.mpr ⟨fun hm => hn ((present_iff _ _).mpr hm), h⟩
    · exact h

theorem step_preserves_committed (s : State) (e : Event) (k : Nat)
    (h : k ∈ s.durable) : k ∈ (step s e).durable := by
  cases e with
  | stage j => simp only [step]; split <;> exact h
  | crash => exact h
  | recover => exact h
  | commit =>
    simp only [step]; split
    · split
      · exact h
      · split
        · exact h
        · exact List.mem_cons_of_mem _ h
    · exact h

theorem run_nodup (s : State) (es : List Event) (h : s.durable.Nodup) :
    (run s es).durable.Nodup := by
  induction es generalizing s with
  | nil => exact h
  | cons e es ih => exact ih (step s e) (step_nodup s e h)

theorem run_preserves_committed (s : State) (es : List Event) (k : Nat)
    (h : k ∈ s.durable) : k ∈ (run s es).durable := by
  induction es generalizing s with
  | nil => exact h
  | cons e es ih => exact ih (step s e) (step_preserves_committed s e k h)

theorem committed_survives_crash_and_retry (s : State) (k : Nat) (h : k ∈ s.durable) :
    (run s [.crash, .recover, .stage k, .commit]).durable = s.durable := by
  simp [run, step, (present_iff _ _).mpr h]

theorem staging_is_not_durable (s : State) (k : Nat) :
    (run s [.stage k, .crash, .recover, .commit]).durable = s.durable := by
  cases hs : s.online <;> simp [run, step, hs]

theorem from_boot_no_duplicate_commit (es : List Event) : (run boot es).durable.Nodup :=
  run_nodup boot es List.nodup_nil

/-- A completed stage/commit really records the key, not merely at most once. -/
theorem stage_commit_records (s : State) (k : Nat) (h : s.online = true) :
    k ∈ (run s [.stage k, .commit]).durable := by
  by_cases hm : k ∈ s.durable
  · exact run_preserves_committed s _ k hm
  · have hp : present k s.durable = false := by
      cases hh : present k s.durable
      · rfl
      · exact (hm ((present_iff _ _).mp hh)).elim
    simp [run, step, h, hp]

/-- A concrete trace: retry before a crash, retry again after recovery. -/
example : (run boot [.stage 17, .commit, .stage 17, .commit, .crash,
    .stage 88, .recover, .stage 17, .commit, .stage 22, .commit]).durable
    = [22, 17] := by decide

/-- Durability-free reference semantics: only control state and emitted keys. -/
def control (online : Bool) (pending : Option Nat) : Event → Bool × Option Nat
  | .stage k => if online then (online, some k) else (online, pending)
  | .crash => (false, none)
  | .recover => (true, none)
  | .commit => if online then (online, none) else (online, pending)

def emitted (online : Bool) (pending : Option Nat) : Event → List Nat
  | .commit => if online then pending.toList else []
  | _ => []

def reference (online : Bool) (pending : Option Nat) : List Event → List Nat
  | [] => []
  | e :: es =>
    let next := control online pending e
    emitted online pending e ++ reference next.1 next.2 es

theorem step_control (s : State) (e : Event) :
    ((step s e).online, (step s e).pending) = control s.online s.pending e := by
  cases e with
  | stage j => simp only [step, control]; split <;> rfl
  | crash => rfl
  | recover => rfl
  | commit =>
    cases ho : s.online <;> cases hp : s.pending <;> simp [step, control, ho, hp]
    split <;> exact ⟨rfl, rfl⟩

theorem step_membership (s : State) (e : Event) (k : Nat) :
    k ∈ (step s e).durable ↔ k ∈ s.durable ∨ k ∈ emitted s.online s.pending e := by
  cases e with
  | stage j => cases ho : s.online <;> simp [step, emitted, ho]
  | crash => simp [step, emitted]
  | recover => simp [step, emitted]
  | commit =>
    cases ho : s.online <;> cases hp : s.pending <;> simp [step, emitted, ho, hp]
    rename_i j
    by_cases h : present j s.durable = true
    · simp only [h, ite_true]
      have hj := (present_iff _ _).mp h
      exact ⟨Or.inl, fun H => H.elim id (fun eq => eq ▸ hj)⟩
    · simp [h, or_comm]

theorem exact_committed_keys (s : State) (es : List Event) (k : Nat) :
    k ∈ (run s es).durable ↔ k ∈ s.durable ∨ k ∈ reference s.online s.pending es := by
  induction es generalizing s with
  | nil => simp [run, reference]
  | cons e es ih =>
    change k ∈ (run (step s e) es).durable ↔ _ 
    rw [ih, step_membership]
    have hc := step_control s e
    have h1 := congrArg Prod.fst hc
    have h2 := congrArg Prod.snd hc
    change (step s e).online = (control s.online s.pending e).1 at h1
    change (step s e).pending = (control s.online s.pending e).2 at h2
    rw [h1, h2]
    simp [reference, or_assoc]

end DurableJournal

#print axioms DurableJournal.from_boot_no_duplicate_commit
#print axioms DurableJournal.run_preserves_committed
#print axioms DurableJournal.committed_survives_crash_and_retry
#print axioms DurableJournal.staging_is_not_durable

#print axioms DurableJournal.stage_commit_records

#print axioms DurableJournal.exact_committed_keys
