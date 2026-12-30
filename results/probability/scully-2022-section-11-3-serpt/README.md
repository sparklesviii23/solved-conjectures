# 179 · Scully, Section 11.3 - SERPT can exceed twice the Gittins mean response time

**Status: Disproved**

In an unlabeled M/G/1 queue, shortest expected remaining processing time (SERPT) can have a mean response time greater than twice the Gittins mean.

The example has 64 service stages and load $1-16^{-64}$. The service requirement has a finite second moment. A policy that uses arrival order within each stage has less than half the mean response time of SERPT. Gittins has a mean response time at most that of the stage policy.

The mean remaining size increases until the final stage. It then stays constant. Thus monotonic SERPT makes the same decisions on this example.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational inequality checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
