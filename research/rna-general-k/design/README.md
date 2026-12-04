# rnadesign — dot-bracket → uniquely designing sequence (WC max-pair model)

Single file `rnadesign.py`, Python ≥ 3.8 standard library only. A C compiler
(`cc`) is optional: the second exact counter is built on first use in `build/`
(or `$TMPDIR/rnadesign-build`).

## Model (exact)
ACGU; pairs A–U, U–A, C–G, G–C only (no G–U); noncrossing; θ = 0 (adjacent
positions may pair); energy −|S|. A sequence w **designs** T when T is
compatible with w and every other compatible noncrossing structure has fewer
pairs. In other words, T is the unique maximum-cardinality structure.

## Usage
    python3 rnadesign.py design '((.))((.))((.))'            # one or more targets
    python3 rnadesign.py design -f targets.txt --json        # one per line, '#' comments
    python3 rnadesign.py design --bio '((((...))))'          # + non-certified realism screen
    python3 rnadesign.py design --allow-outside-class '(.)'  # attempt targets outside K_3
    python3 rnadesign.py check GGACCCCAGGAGACU '((.))((.))((.))'   # verify any sequence
    python3 rnadesign.py classify '((.)).(((...)))'          # K_3 report with reasons
Exit codes: 0 designed or verified, 1 not designed, 2 input error.
Self-tests: `python3 test_rnadesign.py [--quick]`. Fixture replay: `python3 run_fixtures.py`.

## Algorithm
1. **Validation.** Accepts only `(`, `)` and `.`, and the brackets must balance;
   errors report 1-based positions. Then K_k membership is checked (default
   k = 3): no m5, no m3•, no length-1 helix, at most k length-2 helices. The
   tool names the motif or helix that fails. Targets outside the class are
   rejected unless you pass `--allow-outside-class`.
2. **Separated colouring, exact search.** Levels lie in [−D, D], where D is the
   maximum nesting depth. Fix a labelling of each level as gray-only,
   leaf-only or free. A bottom-up bitset DP over the tree (feasible-level
   masks per node and colour) then decides *exactly* whether a proper B/W/G
   colouring exists that respects the labelling. The search first tries the
   two uniform mod-2 labellings. Next it tries the O(D) "GLG window"
   labellings Λ_{π,a}: mod-2 outside, with levels a, a+2 gray-only and a+1
   leaf-only (see CANDIDATE_BW3.md). That step alone solved every K_3 target
   tested, so it is polynomial in practice. Finally it runs a
   branch-and-bound that starts
   from "all free" and branches on a level that a relaxed solution uses for
   both a gray node and a leaf loop. This search is **complete**: it either
   returns a proper separated colouring or proves that none exists, unless the
   node or time limit runs out first ("undecided").
3. **Sequence.** The Haleš et al. construction: unpaired → A, B → G·C,
   W → C·G, gray → A·U / U·A with Jogalekar's orientation rule.
4. **Independent verification.**
   (a) Properness and separation of the colouring are re-checked from the raw
   dot-bracket by separate code.
   (b) Optimum counting with saturating counts uses two unambiguous Nussinov
   decompositions in separate implementations: Python left-anchored
   (n ≤ `--py-limit`, default 400) and C right-anchored (n ≤ `--c-limit`,
   default 3000). They must agree, and the result must be max = |T| with
   exactly one maximum structure.

## Guarantees
- **Soundness.** Status `designed` means the colouring passed the independent
  check, so the sequence is a unique design by the Haleš theorem. That theorem
  is formalised in Lean upstream as
  `RNA.uniqueDesigns_sequenceOfProperSeparatedColoring`. For n within the
  counting limits, this is also confirmed by exact counting. Above the limits
  (for example the 87 483-nt fixture), exact counting is skipped and the output
  says so.
- **Exactness of a negative.** `no-separated-colouring` is a proof (complete
  search) that the target has no proper separated colouring. The test suite
  compares this verdict with brute force over all 3^p colourings.
- **Completeness on K_2 is a theorem.** Step 2's first labellings decide
  uniform mod-2 colourability exactly. Every K_2 target has such a colouring
  (Boury et al. Thm 12 for K_0; Jogalekar Thm 3.3, Lean-formalised, for K_2).
  So the tool always succeeds on K_2 without branch-and-bound. Checked: all
  6 114 K_2 dot-brackets with n ≤ 16 are solved at that step.
- **Completeness on K_3.** The computer-assisted C3 certificate in
  `state/teams/rna-c3-attack/handoff.md` establishes existence of a proper
  separated colouring for each K_3 target, subject to the stated proof and
  verifier assumptions. The search is complete with sufficient resources;
  configured limits can return `undecided`. No additional conjecture is needed
  for the stated model. The proof has not been externally refereed.
- **Polynomial time, conditionally.** If the conjecture C3-GLG holds
  (CANDIDATE_BW3.md; no counterexample is known), the mod-2 and GLG steps
  always succeed on K_3. That costs O(D) DPs of O(n·D/64) word operations
  each, with no branch-and-bound. Tested: all 21 772 K_3 dot-brackets with
  n ≤ 18, all 669 fixtures, and the tower loci up to d = 30
  (runs/glg_check.json).
- **Branch-and-bound cost.** It is exponential in the worst case, bounded by
  2^(2D+1) labellings. In practice: the 87 483-nt S33 counterexample takes
  37 nodes and about 4 s.

## Limitations
- If a K_3 target ever returns `no-separated-colouring`, it would be a
  counterexample to C3-sep. It would not necessarily be undesignable, because
  separability is sufficient for designability and not known to be necessary.
  For such cases (n ≤ 300) `--fallback-iters N` runs a heuristic local search.
  Its output is still exactly verified.
- Outside K_3 the tool still works whenever a separated colouring exists, but
  many targets (for example those with isolated pairs) have none.
- The exact counters are O(n³): the default limits are n ≤ 3000 for C and
  n ≤ 400 for Python.
- Recursion-free and iterative throughout. The bitset search may use O(p ceil((2D+1)/b)) machine limbs for p pairs, nesting depth D, and limb width b; counting uses O(n²) memory.

## Biological realism (separate from the guarantee)
The max-pair model is a combinatorial abstraction. Its designs are **not**
validated predictions for real RNA:
- θ = 0 allows hairpins with 0–2 unpaired bases, which are sterically
  impossible (real minimum ≈ 3). Targets such as `((.))` are not physical.
- G–U wobble pairs exist in real RNA. The design is unique only among
  Watson–Crick structures. `--bio` reports whether uniqueness survives when
  G–U is allowed and when the minimum hairpin is 3. Both checks are exact in
  the max-pair sense, but neither is a thermodynamic check.
- There are no stacking energies, loop penalties, dangles or
  salt/temperature effects. The sequences are low-complexity (A loops, GC/CG
  stems, AU grays): GC-rich, long homopolymer runs, prone to misfolding and
  multimerisation. Use them as seeds for a Turner-model designer (ViennaRNA
  RNAinverse, NUPACK) and check with RNAfold. ViennaRNA was not available on
  this machine, so no thermodynamic validation was performed.
