# Direct steering without utility identification

Brian Hu Zhang, Tao Lin, Yiling Chen and Tuomas Sandholm, [Learning a Game by Paying the Agents](https://arxiv.org/abs/2503.01976v3), ICLR 2026, Section 6, fourth item. Sections 3 and 5 give the learning and steering models.

Can a principal avoid the worst-case round requirement for learning all agent utilities by steering directly to an outcome with near-optimal value?

The principal knows its own utility. It can select correlated private signals and bounded nonnegative payments that depend on the joint signal and the joint action. Agents have a contextual regret bound at each prefix of a horizon of length $T$. The objective is the time average of expected utility less all payments. The benchmark is the best correlated equilibrium with payments.

The question concerns a guarantee against all agents that satisfy the regret condition. The result below rules out that improvement in the worst case, even at constant accuracy.
