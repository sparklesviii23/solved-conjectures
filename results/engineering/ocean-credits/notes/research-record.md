# Research record

- **Idea.** Credits are differences of model runs. They can be added only if the gas exchange is linear in DIC and alkalinity. The sign of the error is the sign of the second derivative of the CO2 pressure on the changes that the projects make.
- **First attempt, wrong for real seawater.** With carbonate alkalinity only, the CO2 pressure is a convex function of (DIC, alkalinity). With borate and water the determinant of the second derivative is negative in each state (the surface is ruled but not developable). So full convexity fails and a condition on the direction of the changes is necessary.
- **Second attempt, correct.** In the frame (change of CO2 concentration, decrease of the hydrogen ion concentration) the form has no curvature in the first direction. Two changes that lower CO2 and raise pH always give a positive value if the carbonate ion concentration is above an explicit value.
- **DIC removal.** Needs only the second derivative with respect to DIC. The proof has no condition.
- **Counterexample.** Random search (3000 oceans) found none. A constructed case (cold water with project 1 in equilibrium, mixed into warm water with weak gas exchange) gives the opposite sign, with a relative size of 1e-4.
- **Responsive atmosphere.** One column: sign proved. Two surface regions: the sign can change after some years, with a small size.
- **Size.** ocean.py, table in PROOF.md, section 8. The error is about 0.35 % per Gt CO2 per year at year 5 for separate runs, and about 1.5 % for linear methods.
- **Correction after a second check.** The simple regional condition for the sharing rules (sup eta <= inf m) is false for an ocean with cold and warm water. The condition C_i <= m A_i fails in some cells of the global model at 5 and 10 Gt per year, but Theta >= 0 is still true there. The texts now use Theta.
- **Not done.** Test with the output of a real global model; near-field plumes; a proof that the alkalinity condition is true in the real ocean.
