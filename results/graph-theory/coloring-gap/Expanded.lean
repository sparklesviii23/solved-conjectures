import Review
import DistanceCount

namespace ColoringGap

inductive Vertex (k M : Nat) where
  | path (j : Fin (k+1))
  | anchor (i : Fin k) (t : Fin M)
  | hub (t : Fin M)
  deriving DecidableEq

variable {k M : Nat}

def site : Vertex k M → Site
  | .path j => .path j.val
  | .anchor i _ => .anchor i.val
  | .hub _ => .hub

def owner : Vertex k M → Option (Fin M)
  | .path _ => none
  | .anchor _ t | .hub t => some t

def embed (t : Fin M) : (s : Site) → valid k s → Vertex k M
  | .path j, h => .path ⟨j,Nat.lt_succ_of_le h⟩
  | .anchor i, h => .anchor ⟨i,h⟩ t
  | .hub, _ => .hub t

@[simp] theorem siteEmbed (t : Fin M) (s : Site) (h : valid k s) :
    site (embed t s h) = s := by cases s <;> rfl

def Adj (x y : Vertex k M) := adjacent (site x) (site y)

theorem adjSymm {u v} (h : adjacent u v) : adjacent v u := by
  cases u <;> cases v <;> simp_all [adjacent, or_comm]

def induced (c : Vertex k M → Fin k) (x y : Vertex k M) :=
  Adj x y ∧ c y < c x

def Proper (c : Vertex k M → Fin k) := ∀ x y, Adj x y → c x ≠ c y

private def pairOwner (e : Vertex k M × Vertex k M) :=
  (owner e.1).or (owner e.2)

private theorem embedOwner (t : Fin M) (u w : Site) (hu : valid k u) (hw : valid k w)
    (hp : privateSite u ∨ privateSite w) :
    pairOwner (embed t u hu, embed t w hw) = some t := by
  cases u <;> cases w <;> simp_all [pairOwner, owner, embed, privateSite, Option.or]

private def GoodPair (c : Vertex k M → Fin k) (e : Vertex k M × Vertex k M) :=
  e.1 ≠ e.2 ∧ ¬induced c e.1 e.2 ∧ ∃ v, induced c e.1 v ∧ induced c v e.2

private theorem copyPair (hk : 0 < k) (c : Vertex k M → Fin k) (hc : Proper c)
    (t : Fin M) : ∃ e, pairOwner e = some t ∧ GoodPair c e := by
  classical
  let d (s : Site) := if h : valid k s then c (embed t s h) else ⟨0,hk⟩
  have restriction (s) (h : valid k s) : d s = c (embed t s h) := by simp [d,h]
  have proper u v (hu : valid k u) (hv : valid k v) (edge : adjacent u v) : d u ≠ d v := by
    rw [restriction u hu, restriction v hv]
    apply hc
    simpa [Adj] using edge
  obtain ⟨u,v,w,hu,hv,hw,uv,vw,uw,ne,hp,rank⟩ := copyObstruction k hk d proper
  unfold Between at rank
  rw [restriction u hu, restriction v hv, restriction w hw] at rank
  have distinct : embed t u hu ≠ embed t w hw := by
    intro he
    exact ne (by simpa using congrArg site he)
  rcases rank with h | h
  · refine ⟨(embed t w hw, embed t u hu), embedOwner _ _ _ _ _ hp.symm,
      Ne.symm distinct, ?_, embed t v hv, ⟨?_, h.2⟩, ⟨?_, h.1⟩⟩
    · exact fun a => uw (adjSymm (by simpa [Adj] using a.1))
    · simpa [Adj] using adjSymm vw
    · simpa [Adj] using adjSymm uv
  · refine ⟨(embed t u hu, embed t w hw), embedOwner _ _ _ _ _ hp,
      distinct, ?_, embed t v hv, ⟨?_, h.2⟩, ⟨?_, h.1⟩⟩
    · exact fun a => uw (by simpa [Adj] using a.1)
    · simpa [Adj] using uv
    · simpa [Adj] using vw

theorem expandedLower (hk : 0 < k) (c : Vertex k M → Fin k) (hc : Proper c)
    (pairs edges : List (Vertex k M × Vertex k M)) (allPairs : ∀ e, e ∈ pairs)
    (en : edges.Nodup) (edgeOK : ∀ e ∈ edges, e.1 ≠ e.2 ∧ induced c e.1 e.2) :
    edges.length + 2*M ≤ (pairs.map (fun e => distance (induced c) e.1 e.2)).sum := by
  classical
  let pick (t : Fin M) := (copyPair hk c hc t).choose
  have spec t : pairOwner (pick t) = some t ∧ GoodPair c (pick t) :=
    (copyPair hk c hc t).choose_spec
  have inj s t (h : pick s = pick t) : s = t :=
    Option.some.inj ((spec s).1.symm.trans ((congrArg pairOwner h).trans (spec t).1))
  let extra := (List.finRange M).map pick
  have xn : extra.Nodup := (List.nodup_finRange M).map pick (fun s t ne h => ne (inj s t h))
  have good e (he : e ∈ extra) : GoodPair c e := by
    obtain ⟨t,_,rfl⟩ := List.mem_map.mp he
    exact (spec t).2
  simpa [extra] using wienerLower (induced c) pairs edges extra
    (fun {_} _ => allPairs _) en xn edgeOK good

end ColoringGap
