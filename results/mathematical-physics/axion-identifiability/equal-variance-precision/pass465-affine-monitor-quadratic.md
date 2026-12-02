# Pass465: two-candidate gain ceiling with a common unknown affine monitor

Use one known-detuning ideal science spectrum R(x)=B+a_sc G Phi(x)^2, with known positive relative scale a_sc and an even aperture on [-1,1]. Let d,e,f be the positive magnitude coefficients of orders 1,2,3 in its normalized Taylor expansion about x=0. Write m_j=E Z^(2j), j=1,2,3. An auxiliary monitor observes exactly M_j=b+a m_j with unknown common gain a>0 and offset b. Assume m_1>m_2>m_3>0, which holds for any nondegenerate smooth probability on the aperture. Then there are at most two admissible values of the absolute science gain G from these finite data. This neither claims whole-spectrum aliases nor includes independent unknown affine responses for each moment.

The Taylor identities are d=G m_1, e=G(m_2/12+m_1²/4), f=G(m_3/360+m_1 m_2/24). With t=1/G, they invert as
     m_1=d t,
     m_2=12 e t−3 d²t²,
     m_3=360 f t−180 d e t²+45 d³t³.
The observable ratio R_m=(M_1−M_3)/(M_1−M_2) is in (1,2): its excess over one is E[W²(1−W)]/E[W(1−W)] with W=Z². The condition m_3−m_1=R_m(m_2−m_1) gives after dividing by t>0
     45 d³ t²+(-180 d e+3 R_m d²)t+360 f−d−R_m(12 e−d)=0.
The leading coefficient is strictly positive, proving the ceiling. For each root one may reconstruct moments and retain only admissible moment tuples. The unknown monitor gain, offset, and the science offset can then be checked against any additional guards. At a positive simple root separated from the other branch and with compact nonzero contrast the inversion is locally Lipschitz, but this statement does not give a global estimator.
