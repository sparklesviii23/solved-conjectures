# 556 · Card guessing with yes/no feedback - Eleven pairs

**Status: Proved by exact computation**

[The earlier calculation by r-nikhil](https://github.com/elder-plinius/V3R1T4S/pull/200) gives the optimal score for eleven pairs. Two independent evaluations of [Congyi Luo’s recursion](https://arxiv.org/abs/2609.25062v1) reproduce the value

$$
P^+_{2,11}=\frac{137912544707079557}{45735706696680000}=3.015423936088\ldots
$$

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Lean](Proof.lean) · [Verification log](verification.txt)

## Statement

A uniformly shuffled deck contains two cards of each of eleven labels. Before each draw the player guesses a label and receives one bit of feedback indicating whether the guess was correct. The objective is to maximize the expected number of correct guesses in all 22 draws.

## Proof

A hit fixes one position. A miss forbids one label at that position. For each label, the number of copies still unfixed and the number of prohibitions determine its contribution to the count of compatible words. The number of draws still to play completes the state.

Write $C$ for the count of compatible words and $W$ for the maximum sum of future scores over those words. For a guess $i$, denote the hit and miss states by $H_i$ and $M_i$. The two outcomes admit separate optimal continuations, so

$$
W(S)=\max_i\bigl(C(H_i)+W(H_i)+W(M_i)\bigr).
$$

[optimal.py](optimal.py) evaluates $C$ by inclusion and exclusion using Appendix A of Luo’s paper. [independent.py](independent.py) removes one prohibition at a time and subtracts the words that violate it. Both evaluations give $W_0=1654950536484954684$ over $C_0=548828480360160000$ equally likely words.

## Verification

Run the following command with Python 3.10 or later and Lean as specified in [lean-toolchain](lean-toolchain).

```sh
bash verify.sh
```

[verify.py](verify.py) compares both integer totals for one through eleven pairs and independently evaluates the literal deck trees through four pairs. [Proof.lean](Proof.lean) proves the one-step Bellman bound and its attainment given optimal branch values, and verifies the reduction of the root fraction. The word counts and state enumeration are computed in Python.
