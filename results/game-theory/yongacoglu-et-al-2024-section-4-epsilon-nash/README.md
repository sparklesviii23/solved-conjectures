# 193 · Yongacoglu et al., Section 4, first question - Finite paths to ε-Nash equilibrium with frozen ε-best responders

**Status: Proved**

In a finite normal-form game, every initial mixed profile has a finite path to an ε-Nash equilibrium for each positive ε. At each step, a player who can gain at most ε keeps the entire mixed strategy. This includes equality at the threshold.

The proof gives a bound of $2^n-1$ changes for n players. It uses a finite graph of sets of players and a fixed point argument. The bound is an upper bound. The proof does not establish that it is sharp.

The check constructs paths for 4,096 three-player games with two actions per player. It uses exact integer arithmetic. The proof allows arbitrary finite action sets and real payoffs.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite path checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
