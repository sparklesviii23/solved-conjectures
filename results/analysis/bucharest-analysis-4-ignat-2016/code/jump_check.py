"""T1 rerun: jump persistence with one-sided linear extrapolation (removes the O(dx) smooth increment).
Checks [u](t) = J exp(-int_0^t (1 - (G*u)(s,0)/2) ds) and J e^{-a1 t} <= [u] <= J e^{-a0 t}.
Also records t * sup_x (u(t,x+h)-u(t,x)) for h = 1, 0.25 (Theorem 5 regime)."""
import numpy as np, json
exec(open("oleinik_numerics.py").read().split("results = {}")[0])  # grid, kernels, rhs
kappa, m = 1.0, 0.4
phi = np.where((x > 0) & (x < 4), m, 0.0)
r = (x >= 4) & (x < 8); phi[r] = m*0.5*(1+np.cos(np.pi*(x[r]-4)/4))
i0 = np.searchsorted(x, 0.0); J0 = 0.4
Kh, Gh = kernels(kappa); u = phi.copy(); dt = 0.01; A = 0.0
def a_at0(u):
    Gu = conv(Gh, u); return 1 - 0.5*(1.5*0.5*(Gu[i0]+Gu[i0-1]) - 0.25*(Gu[i0+1]+Gu[i0-2]))
rows = []; aprev = a_at0(u)
for n in range(2001):
    t = n*dt
    if n % 100 == 0:
        jump = (1.5*u[i0]-0.5*u[i0+1]) - (1.5*u[i0-1]-0.5*u[i0-2])
        pred = J0*np.exp(-A)
        hq = {h: float(np.max(np.roll(u, -int(round(h/dx))) - u)) for h in (1.0, 0.25)}
        rows.append(dict(t=t, jump=jump, pred=pred, rel=abs(jump-pred)/pred,
                         lo=J0*np.exp(-(1+kappa*m/2)*t), hi=J0*np.exp(-(1-kappa*m/2)*t),
                         t_sup_h1=t*hq[1.0], t_sup_h025=t*hq[0.25]))
    if n == 2000: break
    k1,_=rhs(u,Kh,Gh); k2,_=rhs(u+.5*dt*k1,Kh,Gh); k3,_=rhs(u+.5*dt*k2,Kh,Gh); k4,_=rhs(u+dt*k3,Kh,Gh)
    u = u + dt/6*(k1+2*k2+2*k3+k4)
    an = a_at0(u); A += 0.5*(aprev+an)*dt; aprev = an
for q in rows:
    print(f"t={q['t']:5.1f} jump={q['jump']:.4e} formula={q['pred']:.4e} rel={q['rel']:.1e} "
          f"in[e^-a1t,e^-a0t]={q['lo']*(1-1e-3)<=q['jump']<=q['hi']*(1+1e-3)}  t*sup(h=1)={q['t_sup_h1']:.4f} t*sup(h=.25)={q['t_sup_h025']:.4f}")
json.dump(rows, open("jump_check.json","w"), indent=1)
