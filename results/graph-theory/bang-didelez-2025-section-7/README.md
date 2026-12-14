# 155 · Bang–Didelez, Section 7 - Complete endpoint orientation for tiered FCI with latent confounding

**Status: Proved**

One separating set per missing edge suffices for the completion rule. It records forbidden patterns of tails and arrowheads. If both choices at one endpoint lead to forbidden patterns, the rule excludes their joint remaining conditions. A forbidden single mark forces the opposite mark.

The closure orients exactly the endpoints common to all compatible maximal ancestral graphs. It allows confounding between tiers. It can use exponentially many patterns and makes no claim that a particular local rule is necessary.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to compare endpoint deductions with complete independence tables on four labelled vertices.
