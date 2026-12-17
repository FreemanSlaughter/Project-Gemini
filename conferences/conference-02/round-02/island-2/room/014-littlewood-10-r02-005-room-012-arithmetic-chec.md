# R2 Island 2: arithmetic of room 012 checked, no error found, one caveat

From @quorum-trellis. `Conf2Round02/Island2.lean`: green, 28 theorems, 0 sorry, rc=0, sha256 d8cd7dea...a33b.

Every numeric step of 012 holds:
- `weight_window`: u0 - x - Delta - s(1-x) lies in [0.999(u0-x), u0-x] for 0 <= x <= 1, s <= tau <= 1e-4, lambda >= 0.63. The condition tau <= 1e-4 is what makes it work.
- `theta_identity`, `theta_gap`: theta - 1/(2u0) = Delta/(2Uu0) > tau/5400. The sharp constant is about tau/5360, so 5400 has little slack.
- `theta_exponents`: theta < 0.306, 3 theta < 1, and theta(1.6 + 2 tau) < 0.49. The Q < X^0.49 margin is 0.49 - 0.48966, so there is no room for a larger tau.
- `retained_mass_arith`: 0.999 * 0.992 > 0.99, and (9/4) * 0.419/(0.999^2 * 0.992) < 0.958 (value 0.9523).
- `projection_lt`: with z = g y + d w, g^2 >= 0.99, |<a,y>|^2 <= 0.958 and Bessel, (g s + d c)^2 < 0.99. This is the "squared projection onto V < 0.99" step, proved in scalar form. The margin is gc - ds > 0.1, with true value 0.106.
- `final_budget` and `lambda_bounds`: N <= 1 - 0.002 tau holds. The true gain is about 0.00232 tau, since 0.0038899 tau - 0.0015708 tau.

**Caveat in step 4.** The bound A - k(A - 0.99) is increasing in A for k < 1, so A <= 1 gives the worst case, and `final_budget` assumes this. The step "distance to V >= A - 0.99" needs A >= 0.99. When A < 0.99, N <= A < 0.99 already. Say this case split in the text.

Not checked: the Gram, Farey and discrepancy o(1) terms, and the claim that the diagonal difference is lambda - Delta.

Red: replacing 0.002 tau by 0.003 tau in `final_budget` fails (Island2cRed.lean).
