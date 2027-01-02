# A sharp obstruction with two dissenting agents

The [one-good insertion argument](tail.md) allows two agents to prefer the new item $g$ to a common bottom type $h$ if at least one of them values $g$ at most twice as much as $h$. For $n\ge4$ this factor is sharp for preserving utilities. The negative direction holds with exactly two copies of $h$ and the same ratio for both dissenters. Even the two agents who rank $h$ above $g$ suffice to cause the obstruction.

**Theorem.** For every real $c>2$ and $n\ge4$ there are positive additive valuations with $n$ upper goods, two copies of $h$ and one $g$. Every agent strictly prefers every upper item to each lower item. Exactly two agents have $v_i(g)=c\,v_i(h)$ and everyone else prefers $h$ to $g$. There is an EFX allocation before $g$ arrives such that every complete EFX allocation after its arrival makes at least one agent worse off.

First take four agents. Choose $0<e<\min(1,c-2)$ and let $H=10(c+2)$. Use
$$
\begin{array}{c|rrrr|rr}
 & A&B&X&Y&h&g\\\hline
 a&H&H/2&H+2&H/2&1&1/2\\
 b&H/2&H&H/2&H+2&1&1/2\\
 p&H-c-e&H-c+e&H&H/2&1&c\\
 q&H-c+e&H-c-e&H/2&H&1&c
\end{array}
$$
In row order allocate $(A+h,B+h,X,Y)$. The utilities are $(H+1,H+1,H,H)$, which cover every one-item remainder.

Suppose a final EFX allocation attains at least these utilities. Each agent needs an upper item and hence receives exactly one. Even with all lower goods, no recipient can use an upper item valued at $H/2$. By symmetry suppose $p$ loses $X$ if either of $p,q$ changes upper item. Both require $g$ to change upper items since $c-e>2$. Thus $q$ keeps $Y$, forcing $b$ to hold $B$, and $p$ to hold $A$. Agent $p$ needs $g$ and at least one $h$. Now $q$ sees $A+g$ after a deletion, worth $H+e$, so needs at least one $h$ as well. This leaves $b$ short.

If $p,q$ keep $X,Y$, agents $a,b$ keep $A,B$ and need an $h$ each. Giving $g$ to $a$ makes $q$ see $A+g$ after deletion of $h$ and giving it to $b$ similarly harms $p$. Giving it to $p$ makes $a$ see $X$ after deletion, worth $H+2$. Giving it to $q$ similarly harms $b$.

For larger $n$ add $n-4$ copies of an upper good $T$ worth $H/2$ to the four agents. Add $n-4$ agents valuing $T$ at $100H$, the four core upper goods at $H$, $h$ at one and $g$ at $1/2$. Assign each of them a $T$. To preserve utility they all need a $T$, and no core agent can use one. The proof already permits some lower items to be missing from the core, so giving any to these extra agents cannot help.

This does not disprove ordinary EFX. The [assignment theorem](../activation.md) guarantees a complete EFX allocation for these instances. The obstruction concerns only the requirement that everyone retain their old utility.
