# No Semenov-type theorem for matrix languages of finite index or simple matrix languages

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Istrate asked whether Semenov-type results hold for the families $`\mathcal M_f`$ (matrix languages of finite index) and $`\mathcal{SM}_2`$ (simple matrix languages). Semenov’s theorem states that equality of an unambiguous context-free language with a regular language is decidable. We note that the answer is negative for both families: each contains the linear context-free languages, possibly after appending an endmarker, and for linear languages equality with a fixed regular language is undecidable.

## The question

In \[1\], Corollary 3 decides whether a regular or unambiguous context-free language is the factor language of an almost periodic word. It uses, for the second family, Semenov’s result: given an unambiguous context-free $`L_1`$ and a regular $`L_2`$, one can decide whether $`L_1=L_2`$ \[2\]. The author then asks:

> Open Problem 1. Are Semenov-type results true for the families $`\mathcal M_f`$, $`\mathcal{SM}_2`$?

We read a Semenov-type result for a family $`\mathcal F`$ as: given $`L_1\in\mathcal F`$ and a regular $`L_2`$, it is decidable whether $`L_1=L_2`$.

## The answer

<div class="theorem">

**Theorem 1**. *There is no algorithm that, given $`L_1\in\mathcal M_f`$ (resp. $`L_1\in\mathcal{SM}_2`$) and a regular language $`L_2`$, decides whether $`L_1=L_2`$. This already fails for a fixed regular $`L_2`$.*

</div>

<div class="proof">

*Proof.* *Linear languages.* For linear context-free grammars over an alphabet $`\Sigma`$ with $`|\Sigma|\ge2`$, it is undecidable whether $`L(G)=\Sigma^*`$. Indeed, for a Turing machine $`M`$ the set of words over a suitable alphabet that are not valid accepting computation histories of $`M`$, written with every second configuration reversed, is a finite union of linear languages, constructible from $`M`$, and it equals $`\Sigma^*`$ if and only if $`M`$ accepts nothing \[3, Ch. 8\]. Linear languages are closed under finite union, so this is a single linear grammar.

*$`\mathcal M_f`$.* A linear grammar is a matrix grammar of index $`1`$, each matrix consisting of a single rule: every sentential form contains at most one nonterminal. Hence every linear language lies in $`\mathcal M_f`$, effectively, and $`L_1=\Sigma^*`$ is undecidable for $`L_1\in\mathcal M_f`$.

*$`\mathcal{SM}_2`$.* Given a linear grammar $`G`$ with axiom $`S`$, form a simple matrix grammar of degree $`2`$ with a new axiom $`S'`$, a new nonterminal $`X`$ and a new terminal $`c`$. Its matrices are $`[S'\to SX]`$, $`[A\to uBv,\ X\to X]`$ for each rule $`A\to uBv`$ of $`G`$, and $`[A\to w,\ X\to c]`$ for each terminal rule $`A\to w`$ of $`G`$. It generates $`L(G)\,c`$. Hence $`L(G)=\Sigma^*`$ iff $`L(G)c=\Sigma^*c`$. The latter is an equality with a fixed regular language, so it is undecidable for languages in $`\mathcal{SM}_2`$. (If $`\lambda`$-rules are allowed, one can let $`X`$ rewrite to $`\lambda`$ and obtain $`L(G)`$ itself.) ◻

</div>

<div class="remark">

*Remark 2*. Semenov’s theorem concerns unambiguous languages. The question whether equality with regular languages is decidable for unambiguous matrix grammars of finite index, or for unambiguous simple matrix grammars, is not addressed here; the source does not ask it.

</div>

## References

\[1\]  
G. Istrate, Some remarks on almost periodic sequences and languages, arXiv:2211.14613.

\[2\]  
A. L. Semenov, Algorithmic problems for power series and context-free grammars, Soviet Math. Dokl. 14 (1973).

\[3\]  
J. E. Hopcroft and J. D. Ullman, *Introduction to Automata Theory, Languages, and Computation*, Addison-Wesley, 1979.
