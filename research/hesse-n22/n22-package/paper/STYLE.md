# Style and notation for the N22 paper sections

## Language

- Impersonal, direct technical English. Follow ASD-STE100 principles: short sentences (at most about 20 words where mathematics allows), active voice, one term per concept, one operation per instruction.
- No first person ("we", "I", "our"). Use explicit mathematical subjects: "Lemma 4 gives ...", "The verifier checks ...".
- No promotional wording, no narrative about the search, no invented terminology, no unsupported priority claims.
- Define each technical word at first use. Keep one term per concept (see the glossary below).
- Never promote a numerical search to a theorem. Label every claim: **written proof**, **computer-assisted (exact)**, **floating-point only**, or **Lean-verified**.
- Do not claim ASD-STE100 compliance.

## Glossary (use these terms only)

| Concept | Term | Symbol |
|---|---|---|
| finite POVM on C^d with outcome set Omega | measurement | E = (E_a)_{a in Omega} |
| depolarizing map | depolarization | D_v(X) = vX + (1-v) tr(X) I/d |
| orthonormal basis x_1..x_d with a map l: [d] -> Omega | labelled basis | (x, l) |
| POVM of a labelled basis | labelled-basis measurement | Pi^{x,l}_a = sum_{j : l(j)=a} x_j x_j^* |
| convex hull of labelled-basis measurements | projective-simulable set | Sim_d(Omega) |
| sup of v with D_v(E) simulable | threshold of E | v^*(E) |
| inf over all finite measurements | universal visibility | v_d |
| optimal majorant data after the reduction | contact system | (P_i, p_i, A_i)_{i in [n]} |
| rank-one projector of a contact | contact ray | P_i = psi_i psi_i^* |
| weight with sum_i p_i P_i = I/d | contact weight | p_i (sum p_i = 1) |
| PSD matrix with A_i P_i = 0 | cost | A_i, trace s_i |
| normalisation sum_i p_i s_i = 1 | normalized costs | |
| min_i s_i after normalisation | normalized minimum trace | m |
| alpha = (1-v)/d | offset | alpha |
| sum_j [alpha s_{l(j)} - x_j^* A_{l(j)} x_j] | surplus of (x, l) | sigma(x, l) |
| every labelled basis has negative surplus | strict failure | |
| random labelled basis or trace-equal ternary POVM used to produce a basis | strategy | |
| rational data file checked by a verifier | certificate | |
| one certificate covering an interval of m | profile | |
| a rectangle/box in a profile's parameter grid | cell | |

The 3/4 and 19/25 notes use u_i = 9 p_i (so sum u_i = 9, sum u_i P_i = 3I), loss = -surplus, and M = (1/9) sum u_i s_i = sum p_i s_i. When reproducing that argument, state this conversion once and then follow the source notation.

## LaTeX

- Sections are bodies only (no preamble). Start each file with `\section{...}` and labels `\label{sec:...}`.
- Use the macros in `macros.tex`: `\tr`, `\Dv{v}{X}`, `\C`, `\Sim`, `\vstar`, `\Herm`, `\PSD`, `\ip{x}{y}`, `\abs{}`, `\norm{}`.
- Theorem environments: theorem, lemma, proposition, corollary, definition, remark, claim (all numbered in one sequence). Give every result a `\label{thm:...}` / `\label{lem:...}`.
- Every certificate-based statement names its data file, its SHA-256 prefix (first 16 hex digits) and the verifier entry point, and refers to the certificate appendix.
- Rational numbers: write exact fractions, e.g. `141/200`, `\tfrac{19}{25}`.
- Repository paths: give paths relative to `research/hesse-n22/workspace/try/` at commit `a8257b9` in `\texttt{}`. The original #89 commit is `ed298cb`; the free-mass-cover tree is identical at both commits.
