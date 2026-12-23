# OV47-34 — the surface case (dim_C M = 2)

Date: 2026-12-23. Sources: the book text `papers/2208.07188.txt` (v6.0) only. Line numbers
below refer to that file. No literature search was done. Facts used from memory are listed
in §5.

## 0. Result

**Theorem S.** Let M be a compact complex surface with an LCK metric with potential, and
assume κ(M) ≥ 0. Then M is a minimal non-Kähler elliptic surface (a primary or secondary
Kodaira surface, or a properly elliptic surface with b_1 odd). M is Vaisman, and every
Vaisman metric on M is quasi-regular. The leaves of the canonical foliation are the
reduced fibres of the elliptic fibration.

So Q47.34 holds for surfaces too. Together with proof.md (dim ≥ 3) it holds in all
dimensions ≥ 2.

**Stronger form (Q47.35 for surfaces).** The potential is used only to get minimality
(Step 1). So every *minimal* compact LCK surface (not globally conformally Kähler) with
κ ≥ 0 is Vaisman, and all its Vaisman metrics are quasi-regular. Minimality cannot be
dropped: blow-ups give counterexamples (proof.md §4, which works for n = 2).

## 1. Quantifiers

* M: a compact connected complex surface. "LCK with potential" is in the sense of
  Def 12.4 (line 7863): a Kähler cover (M̃, ω̃) with deck group Γ, and φ: M̃ → R_{>0}
  with dd^c φ = ω̃ and γ^*φ = χ(γ)φ for a character χ: Γ → R_{>0}.
* κ(M) ≥ 0: there is k ≥ 1 with H^0(M, K_M^{⊗k}) ≠ 0.
* Conclusion: there exists a Vaisman metric on M (Vaisman type), and for **every** Vaisman
  metric on M, every leaf of the canonical foliation Σ = ⟨θ♯, Iθ♯⟩ is compact
  (quasi-regular, line 5787 / Def 10.12 at line 6393).

## 2. Proof

**Step 0 (M is not Kähler).** The character χ is not trivial. Otherwise φ is Γ-invariant,
so it descends to a strictly plurisubharmonic function on the compact manifold M, which
contradicts the maximum principle. The Lee form θ of ω = ω̃/φ satisfies θ̃ = −d log φ up to
the book's sign convention. If θ were exact on M, say θ = df, then log φ + f̃ would be
constant on M̃, so φ would be Γ-invariant, a contradiction. So M is LCK and not globally
conformally Kähler. By Vaisman's theorem (Thm 4.28, line 2888), M is not Kähler.

**Step 1 (M has no rational curves, so M is minimal).** This is Remark 12.9 (line 7906)
and Step 1 of the proof of Conj 25.44 (line 18154). Here is a direct argument. Let
f: P^1 → M be a non-constant holomorphic map. Since P^1 is simply connected, f lifts to
f̃: P^1 → M̃. Then

  0 < ∫_{P^1} f̃^*ω̃ = ∫_{P^1} f̃^* dd^c φ = ∫_{P^1} d(f̃^* d^c φ) = 0,

by Stokes. This is a contradiction. A (−1)-curve is a smooth rational curve, so M contains
none, and M is minimal.

**Step 2 (M is elliptic and Vaisman).** By Def 25.5 (line 17044), a class VII surface has
κ = −∞. So M, which has κ ≥ 0, is not of class VII. By Step 0 and Step 1, M is compact,
non-Kähler and minimal. Thm 25.6 (line 17053) then says that M is Vaisman. Its proof goes
through Thm 25.36 (line 17826) and Thm 25.27 (line 17556), which give a surjective
holomorphic map π: M → S onto a compact curve. By Thm 25.27, all fibres are elliptic
curves. The Vaisman metric itself comes from Belgun's theorem (Thm 24.39, line 16692).

The Kodaira–Enriques classification (§5) gives the same conclusion. A minimal non-Kähler
surface with κ = 0 is a primary or secondary Kodaira surface. A minimal non-Kähler surface
with κ = 1 is a properly elliptic surface with b_1 odd. A non-Kähler surface never has
κ = 2.

**Step 3 (every Vaisman metric is quasi-regular).** Fix any Vaisman metric g on M. Let Σ be
its canonical foliation. It is a non-singular holomorphic foliation of complex rank 1,
because θ♯ is nowhere zero.

(a) *Compact curves are tangent to Σ.* Thm 7.34(iii) (line 4997) says that every compact
complex subvariety Z ⊂ M is tangent to Σ. The proof (lines 5023–5035) runs as follows.
ω_0 is an exact, semi-positive (1,1)-form with ker ω_0 = Σ. Then ∫_Z ω_0 = 0, so
ω_0|_{T_zZ} = 0 at every smooth point z of Z. For a curve this means T_zZ ⊂ ker ω_0 = Σ_z.
Since both have complex dimension 1, T_zZ = Σ_z.

(b) *An irreducible compact curve C tangent to Σ is smooth and is a leaf.* Take p ∈ C and a
foliation chart (z, w) around p in which the plaques are {w = const}. On C_reg near p,
dw|_C = 0, so w is constant on each connected piece of C_reg. Each local irreducible
branch of C at p is the closure of such a piece. So it lies in the plaque {w = w(p)}. A
1-dimensional analytic subset of a connected 1-dimensional plaque is a neighbourhood of p
in it. So C coincides with that plaque near p. Hence C is smooth at p, and C is open in
its leaf (with the leaf topology). C is compact, so C is also closed in the leaf. The leaf
is connected, so the leaf equals C.

(c) *Every leaf is compact.* Let p ∈ M. Let C be an irreducible component of the reduced
fibre π^{-1}(π(p)) that contains p. It is a compact curve. By (a) and (b), C is the leaf
of Σ through p. So every leaf is compact, and g is quasi-regular.

Step 3 does not use the potential, and it does not use any particular Vaisman metric. It
also does not need the fibres to be smooth: (b) shows that the reduced fibres are smooth.
Leaves are disjoint, so the components of a fibre are pairwise disjoint.

**Conclusion.** M is Vaisman (Step 2), and every Vaisman metric on M is quasi-regular, with
leaf space S (Step 3). ∎

## 3. Remarks

* The prompt suggested a route through deck automorphisms of the base, of finite order.
  That route is not needed. The compact fibres force compact leaves directly, through
  Thm 7.34(iii). Independence of Σ from the metric (Thm 7.34(i), Prop 32.1) is not
  needed either, because Step 3 works for each Vaisman metric separately.
* Remark 16.17 (line 11419) and the text after Theorem 25.43 (lines 18175–18178) say that
  the algebraic-cone method fails in dim 2. Theorem S avoids it: it uses only the
  classification of surfaces and the theorem of Belgun quoted in the book.
* Sharpness. Kodaira surfaces and properly elliptic surfaces with b_1 odd are Vaisman
  (Thm 24.39), and Vaisman metrics have LCK potentials. So the class in Theorem S is
  non-empty, and it consists exactly of these minimal elliptic surfaces.

## 4. Replay

There is no computation. To replay, read the book lines cited above:
`sed -n 2887,2893p; 4997,5036p; 7906,7911p; 16692,16694p; 17044,17060p; 17556,17562p;
17826,17830p; 18154,18160p` of `papers/2208.07188.txt`.

## 5. External facts used (from memory, not re-proved)

* The Kodaira–Enriques classification of minimal non-Kähler surfaces by κ (used only as a
  cross-check in Step 2; the book's Thm 25.6 / 25.36 / 25.27 already suffice).
* Stokes' theorem; Frobenius foliation charts; local irreducible branches of curves.
