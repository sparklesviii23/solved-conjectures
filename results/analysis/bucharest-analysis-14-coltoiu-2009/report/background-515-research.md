**Earlier working note. The current report supersedes this material.**

# 515 — Stein unions and the local Steinness counterexample


**Target.** [Colţoiu, Question 2](https://arxiv.org/abs/0905.2343) asks whether every increasing union of Stein open subsets inside a fixed Stein space is Stein. The archived ANALYSIS-14/answer.md proves several positive cases. The recent negative solution of the local Steinness problem cannot directly be used as a negative solution of this question.

**A compact obstruction.** If $D=\bigcup_jD_j$ with $D_j$ increasing Stein open, every compact $K\subset D$ is contained in some Stein open subset of $D$, by taking a finite subcover and the largest index. This property passes to closed analytic subspaces by intersection. [Kusakabe–Ohsawa, Proposition 6.4 and §6.4](https://arxiv.org/abs/2611.10807) construct a compact $Q$ of the Cœuré–Loeb bundle $E$ in no Stein open subset of $E$. In their graph thickening $W\simeq E\times V$, $Q\times\{0\}$ has the same property by the closed slice. The relatively compact connected component $W'$ used in their Theorem 1.7 contains that same compact set. Thus neither $W$ nor $W'$ is an increasing union of Stein open subsets. This conclusion persists for every intermediate open set containing the indicated compact and for any product with a nonempty complex space.

**Direct check.** The relevant compact consists of all boundaries of the analytic disks of Proposition 6.4 in a fixed compact box, together with the initial closed disk. If a Stein open set contained it, parameters for which the whole disk lies inside would form a nonempty open and closed subset of $(1,2]$, since the holomorphic hull of that compact in the Stein open set is compact and contains every such disk. Their centers escape as $R\downarrow1$, impossible. The same check applies to the scaled disks in row 422 using a compact boundary box and the initial disk.

**Gap.** A separate increasing union in §4 of the preprint has no established open embedding into a Stein space. A local Stein counterexample and an abstract non-Stein increasing union cannot be combined without satisfying both requirements in the same example.
