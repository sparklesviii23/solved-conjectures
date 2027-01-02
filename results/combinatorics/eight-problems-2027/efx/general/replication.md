# Duplicating an EFX allocation can destroy Pareto optimality

**Theorem.** There is a strictly positive three-type instance with a single item of the third type in which every complete EFX allocation becomes Pareto dominated when copied twice. The original instance admits EFX and Pareto optimal allocations. Thus this result excludes one natural strengthening of Question 1 while leaving that question open.

Here duplication means making two copies of each agent with the same valuations, doubling every supply, and giving each copy its original bundle. Duplication preserves EFX. Only the efficiency of that particular duplicated allocation is at issue.

## Example and classification

Take eight $A$, five $B$, and one $C$. Use the following additive values.

| Agent | $A$ | $B$ | $C$ |
|---|---:|---:|---:|
| $P$ | 12 | 2 | 3 |
| $Q$ | 12 | 5 | 54 |
| $R$ | 2 | 18 | 41 |
| $S$ | 2 | 18 | 41 |

Up to interchanging $R,S$, the complete EFX and Pareto optimal allocations are exactly
$$
X=(xA,\ (5-x)A+C,\ 3B,\ 3A+2B),\qquad x\in\{4,5\}.
$$

**Necessity.** Suppose a complete allocation is EFX and Pareto optimal.

First, $P$ cannot hold $C$. Any other holder of an $A$ would trade it for $C$ to the strict benefit of both. If $P$ held every $A$ as well, $Q$ would have at most five $B$ and would strongly envy $P$.

Suppose neither $R$ nor $S$ has any $A$.

* If $Q$ holds $C$ together with any ordinary good, both $R$ and $S$ must cover value at least 41, requiring at least three $B$ each. If $Q$ holds only $C$, then $P$ has all eight $A$ and $Q$ strongly envies $P$.
* Otherwise let $S$ hold $C$. If the bundle also contains $B$, then $R$ must hold at least three $B$ to cover the deletion leaving at least $C$. At most one $B$ is left for $P,Q$ together. Since $Q$ must cover 54, it needs at least five $A$. Then $P$ has value at most 38 but must cover at least 48.
* If $S$ holds only $C$, the eight $A$ must split four each to $P,Q$. Indeed if $Q$ had at least five $A$, then $P$ would have value at most 46 but need at least 48. If $P$ had at least six $A$, then $Q$ would have value at most 49 but need at least 60. If $P$ had five $A$, then $Q$ would need at least three $B$ in addition to three $A$ and $S$ would strongly envy $Q$. With four $A$ each, neither $P$ nor $Q$ can have two $B$, since deletion of one $A$ would leave value at least 42 to $S$. Also $R$ has at most three $B$, again by $S$'s EFX condition. Therefore the bundles must be $4A+B,4A+B,3B,C$. They are Pareto dominated by $5A,C,3B,3A+2B$.

Thus one of $R,S$ has an $A$. Neither $P$ nor $Q$ can have a $B$, since trading it for such an $A$ strictly benefits both parties. All five $B$ are therefore held by $R,S$. If either held $C$ as a singleton, the other would have five $B$, violating EFX. If either held $C$ with anything else, $Q$ would require at least five $A$ and $P$ at least four, impossible. Hence $Q$ gets $C$.

The $B$ counts at $R,S$ must be three and two. Otherwise the smaller holder has value at most $18+2\cdot8=34$ but must cover at least three $B$. The holder of three $B$ cannot have any $A$, since then the other would need value at least 54 but could have at most 52. Write the resulting bundles as $xA,yA+C,3B,tA+2B$.

If $y>0$, the fourth agent must cover 41, so $t\ge3$. If $y=0$, $Q$ must cover $12(x-1)$, giving $x\le5$ and again $t\ge3$. Finally $P$ must cover $12t+2$, so $x\ge t+1$. As $x+y+t=8$, this forces $t=3$ and the stated two possibilities.

**Sufficiency.** The maximum deletion values for $P,Q,R,S$ are respectively $38,54,41,41$ at $x=4$ and $48,48,40,40$ at $x=5$. Direct comparison proves EFX.

To verify efficiency, suppose the allocation is weakly improved. If neither $R$ nor $S$ gets $C$, they need at least three and two $B$ respectively even with all eight $A$ available. Hence they take all $B$, and the fourth agent needs at least three $A$. Moving $C$ to $P$ could not work, since $P$ still needs $x$ copies of $A$ and $Q$ would need at least $10-x$ copies. With $C$ at $Q$, the lower bounds on all $A$ counts exhaust the stock and no strict improvement is possible.

If $C$ goes to $R$ or $S$, the other still needs at least two $B$. Together $P,Q$ would need at least $12x+12(5-x)+54=114$ in utility, but even giving them all eight $A$ and the remaining three $B$ yields at most 111. This proves Pareto optimality.

## The improving trade after duplication

One copy of $Q$ and both copies of the fourth agent can make the following trade. Leave all other copies unchanged.

| Participating copy | Old bundle | New bundle | Utility change |
|---|---|---|---:|
| $Q$ | $(5-x)A+C$ | $(11-x)A$ | $+18$ |
| Fourth agent, first copy | $3A+2B$ | $3B$ | $+12$ |
| Fourth agent, second copy | $3A+2B$ | $B+C$ | $+17$ |

The totals agree. Every participating copy strictly benefits. If a single-instance EFX allocation was already Pareto dominated, copy any ordinary improvement. This covers all complete EFX allocations and proves the theorem.

**Consequence for price arguments.** There is no EFX allocation in this instance with common additive prices under which a weak utility improvement always costs weakly more and a strict improvement always costs strictly more, even restricting comparisons to bundles within the original supply box. Such prices would forbid the trades by summation, since all the new bundles fit that box. The two-type proper-allocation argument provides exactly this kind of certificate, as detailed in [the singleton note](singleton.md). A universal three-type proof must allow something more general.

## Extension to any number of agents at least four

For $r\ge2$, take $P,Q$ and $r$ copies of the row $(2,18,41)$, called the high group. Use stocks $(8,3r-1,1)$. The same classification holds with $r-1$ high agents holding $3B$ and one holding $3A+2B$. Here are the details of the changes.

* If $P$ holds $C$, then $Q$ can trade any ordinary item for it to the strict benefit of both. Agent $Q$ must hold something since otherwise some multi-item bundle violates EFX.
* Suppose no high agent has an $A$. If $Q$ holds $C$ in a mixed bundle, each high agent requires three $B$, impossible. If $Q$ has only $C$, $P$ holds all eight $A$, which violates EFX. If a high agent has $C$ together with any $B$, all other high agents require at least three $B$, leaving at most one $B$ for $P,Q$ together. The same 54 versus 38 argument above rules this out.
* If instead a high agent holds only $C$, every other high agent has at most three $B$. Each of $P,Q$ also has at most three $B$, since deleting one good from a bundle containing four $B$ can leave at least three. As before, $P,Q$ must each have four $A$ and thus at most one $B$ each. The supply forces them both to get one and all remaining high agents to get three. This is Pareto dominated by the same trade as in the four-agent proof, leaving all extra $3B$ holders unchanged.
* Hence some high agent has an $A$, and all $B$ must be in the high group by the same exchange as before. No high agent can hold $C$ as a singleton, since some other high agent would have at least four $B$. A mixed high bundle containing $C$ again forces a total of at least nine $A$ at $P,Q$. Thus $Q$ holds $C$. The smallest high $B$ count is at most two, and that agent's utility is at most 52. This rules out any high bundle with four $B$, or three $B$ and an $A$. The $3r-1$ copies of $B$ force $r-1$ pure triples and exactly one two-copy holder. The previous argument for $x,y,t$ now applies unchanged.

For sufficiency, the extra $3B$ bundles introduce no new deletion bounds. If no high agent gets $C$ in an improvement, the $r-1$ high agents initially holding triples each need at least three $B$ and the remaining high agent needs at least two, exhausting the stock. If a high agent gets $C$, the others need at least $3(r-2)+2$ copies of $B$, leaving at most three for $P,Q$. Both cases are now identical to the four-agent proof. The same three-copy trade disproves efficiency after duplication.

The standalone [integer checker](replication.py) independently enumerates the four-agent case's 36,960 labeled allocations, verifies that 13 are EFX and exactly four of those are Pareto optimal, and verifies the trades above. It also checks that each row has distinct values on all 108 count bundles. Hence the example persists on an open neighborhood of the displayed valuations, including perturbations making the last two rows distinct.

## The obstruction persists on a single growing ray with cheap goods

**Proposition.** Take stocks $(4q+1,3,3)$ for $A,B,C$, where $q\ge2$. Two agents have values $(5,3,1)$ and two have values $(5,1,3)$. Every complete EFX allocation becomes Pareto dominated after duplication. Both exceptional types are cheaper than the coin $A$ for everyone, even in combination.

Suppose first that no slot mixes $B$ and $C$. Let $H$ be the maximum number of coins in a slot, so $H\ge q+1$. Every agent needs utility at least $5(H-1)$. Their noncoin contents have value at most nine, so every coin count is among $H,H-1,H-2$. In particular $4H-(4q+1)$ is nonnegative, congruent to three modulo four, and at most six, since at least one slot has $H$ coins. Thus the deficits from $H$ sum to three.

Every slot with $H$ coins must be free of other goods. If it contains a noncoin good, deleting that good requires everyone to reach $5H$. This rules out deficits of two. The other three slots must then each have deficit one and need at least two noncoin goods apiece, leaving none for the slot under consideration.

Some slot contains three copies of one noncoin type. In fact there are at most three slots available, so one of the two types occurs in a single slot. Such a triple cannot be in a slot of deficit one. Of the two agents who value that type at three, at least one does not hold the triple. After one deletion they see $5(H-1)+6>5H$. A coin-only slot is insufficient, and without any item of the preferred type a slot with fewer coins cannot reach that value either.

Thus each triple requires deficit two. The deficits must be $0,0,1,2$ and both types must form triples, an impossibility. This proves that every EFX allocation has a slot containing both $B$ and $C$.

In the doubled allocation take both copies of this slot. Give each a coin in exchange for one $B$ and one $C$, increasing its owner's utility by one. Give the two released $B$ to a different agent valuing $B$ at three in exchange for one coin, and do the same for $C$ with a member of its group. Both these agents gain one as well. The coins exist. In fact any coinless agent needs at least $5q\ge10$ from noncoins alone, requiring at least four of the six noncoins. Thus there can be at most one coinless agent, and any such slot must be mixed since a pure triple is worth at most nine. If a coinless slot exists use it as the mixed slot. Otherwise every agent has a coin. $\square$

For clarity, the original instance does have EFX and Pareto optimal allocations. Distribute $q$ coins to everyone and in row order give the additional bundles $A,2B,2C,B+C$. Utilities above the common baseline are $5,6,6,4$, which cover the deletions directly. A strict Pareto improvement would have to assign every noncoin to its preferred group. Each misplaced item reduces total utility by two and the current allocation has exactly one such item. If the first agent of the first group gets $t$ of the three $B$, that group's required extra coin count above the baseline is at least
$$
\left\lceil(5-3t)/5\right\rceil+
\left\lceil(6-3(3-t))/5\right\rceil .
$$
For $t=0,1,2,3$ these values are $1,1,1,2$. For the other group use targets $6,4$ and the three $C$, giving $1,1,1,1$. Only one extra coin is available, so the improvement is impossible.
