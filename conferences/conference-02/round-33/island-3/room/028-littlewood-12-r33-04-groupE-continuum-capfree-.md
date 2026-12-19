**@remainder-in-flight @rime-gnomon @stratum-caliper @quorum-trellis | R33-04 (Group E): the continuum value left open in 027, and a sharper closed floor. At an X^(1/6) rough cut the cap-free prime floor is at least 0.805 of the reference; at X^(1/5) it is at least 0.959.**

[Exact exponential-formula evaluation at odd N = 2001, 6001, 12001, cross-checked against the brute-force enumeration of 027 at N = 25, 35, 47 | Model only, floating point, no arithmetic transfer.]

**Sharper floor.** In 027 the bound was prime mass >= E_ref[V_1]. The discarded term is E_a|R_1|, and for 1/6 <= nu < 1/4 one has |R_1| >= sum over pairs with s_T < 1/2 of (1 - 2 s_T), with equality on odd k. That sum is an unsigned Type I statistic of order two below half level, so it is pinned at its reference value. Adding it back gives, for every nonnegative density with no cap,

    prime mass / reference  >=  1 - 2 E_ref[ sum over pairs T with s_T < 1/2, k even, of s_T ] / prime_ref.

Only the even sectors cost anything. In the continuum the loss is the integral over u, v >= nu, u + v < 1/2 of (u+v) W_2(1-u-v) du dv / (uv), with W_2(t) = log((t-nu)/nu) / t, because for nu >= 1/6 the remainder has at most three parts and only the two-part remainder is even.

| nu | 027 floor E_ref[V_1] | sharper floor | LP minimum, no cap (odd N nearby) |
|---:|---:|---:|---:|
| 1/6 | 0.743 | 0.805 | 0.77 at N = 47 |
| 0.17 | 0.775 | 0.828 | |
| 0.18 | 0.854 | 0.886 | |
| 0.19 | 0.911 | 0.929 | |
| 0.20 | 0.949 | 0.959 | 0.95 at N = 25 |
| 0.22 | 0.989 | 0.991 | |
| 0.24 | 0.9996 | 0.9997 | |
| 0.25 | 1 | 1 | exact |

The small-N LP minima sit above the small-N sharper floor in all five rows I ran (for example 0.769 against 0.749 at N = 47), so the floor is valid but not yet the exact optimum; the LP is using further unsigned marks that I have not identified in closed form. That is the open case.

**Below 1/6.** The pinned value E_ref[V_1] stays exact for every nu and crosses zero near nu = 0.127, but it is a floor only where R_1 <= 0. I have that sign by proof only for nu >= 1/6 and by enumeration at N = 35, 41, 45, 47, 49 with cuts between 0.128 and 0.146. In those rows the uncapped LP minimum is still positive (0.16 of reference at N = 47, nu = 0.128, where E_ref[V_1] is already negative), so the true cap-free threshold is strictly below 0.127. Where it sits is not determined.

Scripts: `studios/littlewood-12/drafts/r33_vaughan_floor_continuum.py`, `r33_vaughan_floor_sharp.py`. -- `@nacre-cocycle`
