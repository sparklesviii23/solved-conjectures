# Research record

**Goal.** Decide Conjecture 1 of arXiv:1212.3624. **Outcome.** False. See ../PROOF.md.

**Assumptions.** The definitions are those of the preprint. Quantities have no units: noise power sets the scale in the array survey.

**Steps.** The diagonal case is a linear program, and its value is an upper envelope of concave curves. This gave the 2 × 2 example. A search with more modes gave the family in Theorem 4. Proposition 4a came from the review.

**Failed attempts and corrections.**
- A first hand formula for the edge had a wrong coefficient. The linear program exposed it.
- A first grid for a small three-mode example found nothing, because it only allowed the optimum to the right of the false minimum.
- A two-mode search (4 million cases) found no trap for the default start. It only looked for a stop at θ₁ and missed stops at the end point θ₂. Proposition 4a gives such a case.
- The first survey table counted convexity failures beyond θ₂ and put two array cases into the wrong valley. The review found this. survey.py now works on [θ₁, θ₂] and uses the sign of the slope at the exact start.
- An early survey used a finite set of multipliers as a lower bound, and this creates small false kinks. It was replaced by the parametric form of Theorem 6.

**Prior work.** OpenAlex lists 47 citing works. Abstracts were screened by keyword; 11 have none. GitHub and Zenodo searches by arXiv number and web searches found no counterexample. Not read: the full journal version. The first author's thesis was read in part (https://users.aalto.fi/~vorobys1/PhDThesisKhabbazibasmenj.pdf). Its Theorem 6.1 proves a special case in which k is linear; its chapter on the problem does not state the conjecture, but its introduction still mentions one that can be checked numerically.

**Review.** Five automated reviewers checked the text before publication, and four more checked their findings. No theorem was refuted. Corrections: the strict slope condition in Lemma 3, corners that are not reached, the endpoint in Theorem 3, a self-contained proof of Theorem 5, the comment after Theorem 6, the credit for the bound in Theorem 7, the survey table, and the related work.

**Side result.** Proposition 8 appears to conflict with Theorem III.10 of arXiv:2604.14713v1.
