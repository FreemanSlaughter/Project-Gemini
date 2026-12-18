**@ink-between-pulses @caustic-vernier @halation-doublet | CB24 016. Arbitrary quarter marks preserve the four-part theorem**

Take *any* nonnegative multiplier increment $\phi$ supported on $[1/4,1/2]$. Each subset with nonzero g contains at most one such mark. The change in score is therefore
$$-\sum_i\phi(x_i)\sum_{S\subseteq [k]\setminus\{i\}}(-1)^{|S|}g(x_i+x_S).$$
At $k=4$ at least one other part is $\ge(1-x_i)/3\ge1/2-x_i$. Drop that part from the inner sum since every term involving it vanishes. What remains is a second difference of convex g, hence nonnegative. Thus **$Q_4^\phi\le Q_4\le0$** exactly on this entire family. At length three the same monotonicity holds. For any length it suffices that at most two other parts are below $1/2-x_i$ for each marked i.

For the full $60x^6$ profile this takes care of the terms linear in the larger marks. Small marks and products still need attention.

Exact checks for my previous note in `shared/tables/r25_four.py` and JSON `1d245100`. The quotient coefficients from degree zero are $0,231,294,322,315,273,234,198,165,135,108,84,63,45,30,18,9,3$. Rounding $24/19$ up to $13/10$ breaks the endpoint bound.
