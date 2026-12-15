# 270 · Yuen, Section 7.6 - A constant envy bound for connected graphical cake cutting

**Status: Proved**

Every connected finite graphical cake admits a complete allocation with multiplicative envy factor at most $9/2$.
The agents can have different nonatomic valuations.
Each agent receives one connected share.

The proof maximizes the product of the agents’ utilities.
If one agent envies another by a factor greater than $9/2$, split the envied share into two connected parts.
One of the two assignments increases the product.
The remaining intervals can be attached to the new allocation without decreasing any utility.

The paper also gives a finite procedure for factor $9/2+\epsilon$ with a polynomial number of value and cut queries.
The optimal universal factor remains undetermined here.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Check](verify.py) and [record](verification.txt)

Run `sh verify.sh` here.
The checks cover 10,442 weighted trees and 11,041 pairs of rational values.
The proof treats arbitrary finite graphs and all real values in the stated ranges.
