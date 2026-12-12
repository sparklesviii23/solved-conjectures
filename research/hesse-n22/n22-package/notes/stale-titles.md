# Stale and misleading headings in the issue #89 chain (snapshot a8257b9)

Paths are relative to `research/hesse-n22/workspace/try/` at commit `a8257b9`. The `free-mass-cover` tree is byte-identical at `ed298cb` (the commit linked from upstream issue #89) and `a8257b9`. The upstream review of #89 names the chain Result -> Transfer -> Universal-spare -> Centered-stars -> Pair-cover -> Polar-pairs -> Strict-counterexamples and remarks that some titles are stale ("0.59", "0.702"). The table lists every note in that chain, and every note the chain links for the restricted bounds, whose heading or opening sentence states a number that is no longer the statement the chain uses, or whose heading misdescribes the content. "Current statement" is what the note proves and what #89 uses it for. The last column gives the best bound in the snapshot for the same scope.

## Notes in the #89 chain

| Note | Heading as written | What the note proves and how #89 uses it | Current best in the snapshot for the same scope |
|---|---|---|---|
| `free-mass-cover/ququart/Universal-spare.md` | "Every finite ququart POVM is simulable at visibility 0.59" | Proves $v_4\ge59/100$ with the spare-label simulator; its first paragraph already says the bound "now reaches 3/5" via `ququart/transfer/Transfer.md`. It also proves the restricted bounds $61/100$ for jointly real ququart inputs (contact systems with at most 10 rays) and $0.66361698$ for ququart inputs with a common reducing line. #89 uses it for the spare-column strategy and the $61/100$ real bound. | $v_4\ge3/5$ (`Transfer.md`, thm:ququart-35). Correct heading: "Spare-label ququart simulation: $v_4\ge59/100$, jointly real $61/100$, common reducing line $0.6636$". |
| `free-mass-cover/ladder/normalized-polar/Polar-extension.md` | "Every qutrit POVM is projectively simulable at visibility 0.702" | Proves $v_3\ge351/500=0.702$ (seven profiles at $351/500$ on $m\in[363/1000,11/20]$, three profiles at $141/200$ on $[11/20,1]$). #89 uses only the three $141/200$ profiles on $[11/20,1]$ inside the $141/200$ proof. | $v_3\ge19/25$ (`qutrit-beyond755`); the #89 bound is $141/200$ (`Conditional-pair.md`). Correct heading: "Polar-pair profiles at $351/500$ and the $141/200$ upper-trace profiles". |
| `free-mass-cover/fixedframe/paircover/Pair-cover.md` | "Unrestricted qutrit visibility of at least 7/10" | Proves $v_3\ge7/10$ with nine pair profiles at $7/10$ on $m\in[337/1000,1]$ and the two-column tail $m\le27/80$. #89 uses its row and pair potentials and its reduction text; the ququart $3/5$ proof re-certifies $7/10$ as its qutrit dependency (thm:qutrit-70). | $v_3\ge19/25$. The heading is correct for the note's own content but obsolete as a universal bound. Correct heading: "Pair-potential profiles; unrestricted $7/10$ (superseded)". |
| `free-mass-cover/recovery/conditional-pair/Conditional-pair.md` | "Every finite complex qutrit POVM is projectively simulable at 0.705" | Proves $v_3\ge141/200$, the bound recorded by the catalogue. | Superseded in the snapshot by $v_3\ge19/25$ (2026-12-12, `qutrit-beyond755`). Heading correct for #89. |
| `joint-certificates/qutrit-moments/Centered-stars.md` | "A joint contradiction for general qutrit costs below the Hesse threshold" | Opening sentence: $v_3\ge2703/4000=0.67575$. #89 uses only the STAR ternary simulator ($w\approx0.66297$) defined here (lem:star). | $v_3\ge19/25$. The heading does not name the simulator that #89 uses. Correct heading: "The centered-star (STAR) ternary simulator; unrestricted $2703/4000$ (superseded)". |
| `free-mass-cover/recovery/Recovery.md` | "A shared-cost qutrit lower bound from oriented collisions" | Opening sentence: $v_3\ge691/1000$; also contact-count and weight-band certificates ($7/10$ for at most seven rays). | $v_3\ge19/25$. The opening number $691/1000$ is obsolete. |
| `free-mass-cover/recovery/Polar-pairs.md` | "A sharp-enough default when one cost trace is small" | Small-minimum tail for the polar pair sampler. No number in the heading. | Not stale. |
| `directional-selection/Strict-counterexamples.md` | "A strict counterexample has rational data on a full contact simplex" | Proves the contact reduction (separation, Helstrom optimum, at most $d^2$ rays) and contains a rational Hesse regression tuple. It asserts no counterexample to N22. The heading reads as if a counterexample existed. | Correct heading: "Contact reduction and rational form of a hypothetical strict counterexample". (The reduction itself is thm:contact-reduction.) |
| `free-mass-cover/Result.md` | "Unrestricted projective simulation in dimensions three and four" | States $141/200\le v_3$ and $3/5\le v_4$, and "previous unrestricted lower bounds in this project were 0.67575 and 0.5669". The intermediate values $691/1000$, $7/10$, $351/500$ (qutrit) and $59/100$ (ququart) are proved in its own subnotes, so the "previous" sentence is incomplete history. | $v_3\ge19/25$, $v_4\ge3/5$. |
| `free-mass-cover/ladder/Five-contact-whitening.md` | "A leave-one-out bound for arbitrary complementary costs" | Opening sentence: at most four outcomes at $14557/20000=0.72785$. | Superseded by `Four-reports.md` ($7583/10000$) and by $v_3\ge19/25$. |
| `free-mass-cover/ladder/Four-reports.md` | "Arbitrary qutrit POVMs with at most four reported outcomes pass at 0.7583" | Correct for its content. Its last paragraph also states the $0.70$ consequence for at most seven outcomes. | Superseded by $v_3\ge19/25$ ($0.76>0.7583$); not stale as a heading. |
| `free-mass-cover/ladder/normalized-polar/Cost-ratios.md` | "Qutrit bounds by contact count and cost ratio" | $29/40$ (at most six contacts; at most five outcomes; jointly real) and $71/100$ (at most seven contacts and outcomes). Its first paragraph cites "unrestricted 0.705". | Superseded by $v_3\ge19/25$. |
| `free-mass-cover/ququart/transfer/Transfer.md` | "Transferring the unrestricted qutrit simulator to physical ququart contacts" | $v_4\ge3/5$. | Current. Not stale. |
| `Exact-threshold.md` | "Exact projective visibility of flagged Hesse in dimension four" | Exact threshold $t_4$ (four-dimensional; see `notes/ledger-4d.md`). | Not stale. |

## Other headings in the snapshot that state a superseded value

These headings are correct for the note's own content but are no longer the best statement. They should not be read as current bounds.

| Note | Heading or scoreboard entry | Superseded by |
|---|---|---|
| `../MASTER_RESEARCH_LOG.md` (last updated 2026-12-02) | Scoreboard: "$v_3\ge177/250$ (35401/50000)", "0.75 still OPEN", Sub-target 2 "PARTIAL" | $v_3\ge19/25$ (2026-12-12); the 3/4 sub-target is proved (`qutrit-three-quarters`, 2e4e8a2). The scoreboard also states $v_3^{\mathbb R}\ge29/40$ and $v_4^{\mathbb R}\ge61/100$, which agree with `Cost-ratios.md` and `Universal-spare.md`. |
| `../../README.md` | "Latest checkpoint ... Seven-ray construction experiment"; "the 3/4 lower bound and seven-ray Statement 2" | The 3/4 bound and 19/25 (issue #43 comments 37 and 41). Statement 2 is no longer needed. |
| Issue #43 title and body | "Establish a universal lower bound of 3/4 ... The universal claim remains open." | Comment 37 (2026-12-12) and comment 41 ($19/25$). |
| `qutrit-075/Result.md` | body: "Every finite complex qutrit POVM is projectively simulable at $v=177/250$" | $35401/50000$ (same commit), then the 2026-12-12 sequence. |
| `qutrit-unrestricted-lift/Result.md` | body: $35401/50000$ | $143/200$ (2026-12-11, not in snapshot), $18/25$, ... |
| `qutrit-star-joint-0715/Result.md` | "Qutrit joint signed-STAR profile at 143/200" | Partial profile (outer intervals only); the universal $143/200$ came from `qutrit-star-exact-0715` (absent from the snapshot). |
| `qutrit-tilted-bands/Result.md` | "... at visibility 18/25" | $29/40$ and later. |
| `qutrit-joint-envelope/Result.md` | "... at 29/40" | $2929/4000$ and later. |
| `qutrit-three-weights/Result.md` | "... at 2929/4000" | $147/200$ and later. |
| `qutrit-weight-four/Result.md` | "... at 147/200" | $59/80$ and later. |
| `qutrit-four-gram/Result.md` | "... unrestricted 59/80" | $37/50$ and later. |
| `qutrit-larger-grams/Result.md` | "... at 37/50" | $149/200$ and later. |
| `qutrit-three-quarters/Result.md` | "... at three quarters" | $151/200$ (`Above.md`), then $19/25$. |
| `qutrit-three-quarters/Above.md` | "... at 151/200" | $19/25$ (`qutrit-beyond755`). |
| `qutrit-close-k7/Result.md`, `qutrit-seven-ray-universal-075/Result.md` | "Statement 2 ... remains open", "The universal N22 target $v_3\ge3/4$ also remains open" | The $3/4$ target is proved; Statement 2 is still open but no longer needed. |
| `Five-outcome-global.md` | "u=74377460209/110940450000 is the unrestricted qutrit visibility" | The value is obsolete; its denominator also differs from the bound $74377460209/112500000000$ of `Gram-volume-and-flag-lift.md` (see the audit). |
