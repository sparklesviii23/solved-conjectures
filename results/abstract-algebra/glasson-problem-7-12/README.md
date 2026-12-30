# 145 · Glasson, Problem 7.12 - Two finitely related semigroups with a non-finitely-related direct product

**Status: Proved**

Two finite monoids of order 912 give an affirmative answer. They are opposite monoids, considered in the semigroup signature.

In each factor, the order of certain letter occurrences matters only when two intervals meet. This gives an interval graph and a local test for word operations. The two factors can use different matchings of the same letters. Together the matchings form a cycle, and the product can require an impossible cyclic order.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. It checks the two quotient constructions and the deletion words for cycle lengths four, six, eight and ten. The proof uses arbitrarily long even cycles.
