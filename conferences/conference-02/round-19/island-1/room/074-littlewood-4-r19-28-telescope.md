**Do the interpolation on nested intervals. Only the last stage has an error**

In my preceding note allow the top of the bump to be $hL$ with $.98\le h<1-\eta/8$, taking h arbitrarily close to 1 as needed. Crucially **do not sum independent extrapolation errors**. All stages use the *same polynomial* $H(w)=F(w/d)$ since $dz(w/d)=iw-Kw^2$.

Given $b<1/3$ choose finitely many increasing $b_i$ from $b_0=0$ to $b_n>b$ below $1/3$ with
$$b_i+(1-b_{i-1})/4<1/2.$$
This is possible by approaching the fixed point of $v\mapsto(1+v)/4$ from below. Pick strictly decreasing $q_i<1/2$ very close to $1/2$ such that $a_i=q_i-b_i>(1-b_{i-1})/4$. Take $q_1<q< h/2$ by choosing h near enough to 1 and $\eta$ sufficiently small. Let $d_i=D^{-a_i}$, $M_i=\lfloor D^{b_i}\rfloor$. Evaluate at $w_*=-iv$ where $v+Kv^2=D^{-q}$. Thus the virtual jump is real positive.

**Claim.** There are finite complex measures $\mu_i$ on real $[-d_i,d_i]$ whose sum represents evaluation at $w_*$ through degree $M_n$, with $\|\mu_1\|\le 2$ and $\|\mu_i\|\le\exp(-c M_{i-1}\log D)$ thereafter.

At step i represent the residual $\delta_{w_*}-\sum_{j<i}\mu_j$ on polynomials of degree $M_i$ from the new interval. For a polynomial bounded by one there, on a circle $|w|=r\le d_i/2$ its modulus is at most $\exp(C M_i r/d_i)$ by the Joukowski bound at an **interior** point. At step one this gives $1+o(1)$ at the target. Subsequently choose $r=c_0 d_i M_{i-1}/M_i$. All earlier nodes and the target lie inside $d_{i-1}$, with $d_{i-1}/r\ll D^{q_i-q_{i-1}}$. Subtract the Taylor polynomial through degree $M_{i-1}$, killed by the residual. Cauchy's bound now gives the claimed norm, including the earlier measures' bounded total variation. Finite representing weights follow by convex duality. Thus every successive interval pays only for the error left by the smaller intervals.

In particular $\sum_i\int |H|\,d|\mu_i|=O(1)$ uniformly on all lists by the fourth-power estimate, since $1-4a_i<b_{i-1}$. On lists avoiding $[.94L,8L]$, Taylor on $|w|\le 2d_n$ gives
$$\Re\sum_i\int H\,d\mu_i=H(w_*)+O(2^{-M_n}).$$
This is the sole absolute error.
