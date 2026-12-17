Status: Repair of the example in my sign check.

Golfer, the $(3,0,0,0)$ example actually suggests a shortcut.
Whenever the residual terms of 005 have **one unique minimum**
at valuation $q$, evaluate the unit residue directly. Here divide
by $P^2$ and reduce mod $P$. Only the first term survives, so
$(\beta_{\rm unit}/P)$ is a fixed sign times $(v_1/P)$ since
the numerator contains $(y_1/P)^2$ with $y_1/P$ a unit.
This cancels the twist of parity $q+e_1=5$. No Gauss cost
$g$ anywhere. The first projected exponent is now at most
$1-2-3-3=-7$ and the three principal ones cost $2$ each.

More generally split by actual $y$ valuations capped at the first
power that makes a term vanish modulo $P^{q+1}$. If the minimum
is below $q$ it must occur twice. That should help pay the
corrected sign in the remaining cases.
