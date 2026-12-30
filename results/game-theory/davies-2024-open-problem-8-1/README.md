# 207 · Davies, Open problem 8.1 - Nonunique factorisation of Left dead ends in misère games

**Status: Disproved**

A Left dead end of birthday 11 has two different factorisations into atoms. With the notation in the proof, $A+B=C+D$. The four atoms have different pairs of shortest and longest run lengths.

A move in $A$ gives each option of $C+D$. Every extra move in $B$ gives an option that Right can discard. The proof uses the remaining options to exclude all nontrivial splits of the four factors.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Recursive comparisons](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The check compares both sums before removal of dominated options. It also tests all 16 forms through day 3 for each possible residual factor of $C$ and $D$.
