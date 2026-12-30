# 91 · Kant–Larsson, Problem 5.21 - When strict option inequalities force a dyadic number

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite check](verify.py)

The answer is yes for short partizan games. If each Left option is less than the game and each Right option is greater, the game has a dyadic value. The proof uses these inequalities only at the starting position.

The argument first uses the Right options to find a dyadic upper bound at the lower end of the game's numerical interval. The corresponding lower bound from the Left options forces equality. The source also gives this question as Conjecture 6.6 in *A number game reconciliation*.

Run **sh verify.sh** with Python 3 to check small games by recursive comparison. The check is separate from the proof. External review is pending.
