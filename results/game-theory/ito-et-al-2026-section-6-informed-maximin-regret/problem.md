# Instance-dependent regret for informed learning in bilinear games

Shinji Ito, Haipeng Luo, Arnab Maiti, Taira Tsuchiya and Yue Wu, [Adversarial Learning in Games with Bandit Feedback. Logarithmic Pure-Strategy Maximin Regret](https://proceedings.mlr.press/v336/ito26a.html), Sections 2, 5.2 and 6.

The action sets are finite. The mean reward is $u(x,y)=x^\top A y$. The learner observes the reward and the opponent’s action after each simultaneous move. The opponent can adapt to the past. The pure security value is $v^*=\max_x\min_y u(x,y)$.

What geometric quantity gives matching bounds for expected cumulative shortfall from $v^*$? Theorem 6 gives $O(d_x^2 d_y^2\log^2(T)/\Delta_{\rm lin})$ with $\Delta_{\rm lin}$ the smallest positive shortfall. The answer should recover instance-optimal linear bandits when the opponent has one action.
