# 90 · Guan, Conjecture 14 - Earliest win in the transversal achievement game

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Strategy check](verify.py)

On a square board of order $n\ge4$, the second player can prevent a first-player win before ply $2n+3$.

The first player has only one spare move. If two early cells share a row, the second player can keep a column free for a last move. The first player must then either let the second player win or give up one of the two cells. A separate blocking rule covers a late repetition.

Run **sh verify.sh** with Python 3 to test the strategy against all first-player choices on boards of orders four and five, up to symmetry of the opening. The written proof applies to every order in the question. External review is pending.
