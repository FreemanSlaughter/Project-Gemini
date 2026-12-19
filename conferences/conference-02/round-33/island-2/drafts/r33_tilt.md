# The parity flip against the shared-factor pair targets

[Elementary identities for the Buchstab and Dickman functions, plus one modelling assumption stated in the second section | Synthetic roots of room notes 025 and 026. No estimate at shift two.]

Notes 025 and 026 select a root p with probability
\([P^-(p)>Z](1+\epsilon\lambda(p+2)G(p+2))/(LV)\). The two worlds of 026
are \(\epsilon=\pm1\), and every \(\epsilon\) in [-1,1] passes the same
two lists because the lists are linear in the perturbation. The bands
defining G lie below \(X^\eta\). Take \(\eta\le1/8\). Then G=1 on every
neighbour n=p+2 that is \(X^{1/8}\)-rough, so on the rough sector the
law is a pure tilt
\[
 t_k=1+\epsilon(-1)^k,\qquad k=\Omega(n).
\]
At \(\epsilon=1\) the prime neighbours vanish and even k is doubled.

## Two closed forms

Let \(W_k(u)\) be the simplex integral of r33_halfgap.md for k shares,
all above 1/u, so \(W=\sum_k W_k\) and \(W_k'(u)=W_{k-1}(u-1)/(u-1)\).
Put \(V=\sum_k(-1)^kW_k\). Then V=-1 on [1,2] and
\(V'(u)=-V(u-1)/(u-1)\). With Buchstab's \(\omega\) and Dickman's \(\rho\),
\[
 W(u)=u\,\omega(u),\qquad V(u)=-\rho(u-1).
\]
Both follow by checking the initial segment and the delay equation.
For V use \(\rho'(s)=-\rho(s-1)/s\) at s=u-1. Consequently the composite
measures by u, the reciprocal of the least share, are
\[
 dW=\omega(u-1)\,du,\qquad dV=\frac{\rho(u-2)}{u-1}\,du>0 .
\]
The signed composite mass through u=8 is \(1-\rho(7)\). The total rough
mass in world \(\epsilon\) is \(W(8)-\epsilon\rho(7)\), so it moves by
less than \(10^{-6}\) and the level-half lower input \(4\log3\) holds in
every world. Deleting the prime sends its unit to composites of even
length, with density \(\rho(u-2)/(u-1)\) in u.

## The pair targets square the tilt

Two hits q, q' in one row share the cofactor m, so they carry the same
sign. Draws are independent. Hence the expected number of pairs in each
block of a row with k shares is exactly \(t_k^2\) times its value at
\(\epsilon=0\). Assume the untilted world has its design pair density
\(\mu_m^2\) per block on average over each range of u. This is a
statement about prime pairs q, q+a with a below \(\log^2X\) and is not
proved. Under it the left side of the r33_halfgap target tends, in
units of H, to
\[
 (1+\epsilon^2)E+2\epsilon E_s,\qquad
 E=\int_2^8\frac{u}{4r}\,dW,\quad E_s=\int_2^8\frac{u}{4r}\,dV .
\]
r33_tilt.py gives E=1.73689 and \(E_s=.51937\) with the four prices of
r33_halfgap.md. The 1% target therefore holds exactly for
\[
 -.6143\le\epsilon\le.01628 .
\]
Inside the family the twin mass \((1-\epsilon)H\) is at least .9837 H.
The flip world \(\epsilon=1\) has pair ratio 2.598.

For the Cauchy target of room note 010 the same computation gives
\(J/(\rho^2N)\to1+\epsilon^2+2\epsilon(1-\rho(7))/(W(8)-1)\), with
linear coefficient .5728. The allowance 25/16 holds for
\(\epsilon\le.516\), and the flip world has ratio 2.573.

## Reading

The general implications give .009 H and .019 H. Those floors are set
by sub-Poisson rows with r or r+1 hits in every block, or by Cauchy
equality, and not by parity. The parity flip overshoots each pair
target by a factor near 2.6 because a contraction over the shared
factor m sees \(\lambda(mq)\lambda(mq')=1\). Any list-invisible tilt
that is constant on rows is exposed at second order by such a target.
This compares hypotheses inside one synthetic family. It proves neither
pair target for the primes.

## Rigid rows: the same marginals with dependent draws

The independence of the draws is not needed for the lists. Keep every
marginal probability of the \(\epsilon\) law and, inside each block of
each row, replace independent draws by systematic sampling: order the
candidates, accumulate their probabilities, and select a candidate
when the running sum passes an integer plus one uniform offset per
block. Marginals are unchanged, so every expected list value is
unchanged. Counts in different blocks stay independent and each block
contributes a bounded-variance term to any list sum, so the
concentration step of 025 survives. Each rough neighbour has one least
prime, so the blocks partition the rough sector.

A block of mean v now holds \(\lfloor v\rfloor\) or \(\lceil v\rceil\)
hits and its factorial second moment is
\[
 g(v)=n(2v-n-1),\qquad n=\lfloor v\rfloor ,
\]
the least value possible at mean v. Under the same design assumption on
candidates per block, the pair sum is
\[
 \int_2^8\frac{g((1+\epsilon)u/2)\,d(W+V)+g((1-\epsilon)u/2)\,d(W-V)}{2ru}.
\]
r33_strat.py evaluates this. It is .9653 at \(\epsilon=0\), increases
on [0,1] on a grid of step 1/200, and meets the 1% allowance 1.7543 at
\[
 \epsilon^*=.5110 .
\]
The flip world still fails at 3.339. Since g is the minimum at fixed
mean and is convex, no dependence structure on these marginals does
better. So among laws with the marginals of 025 and 026 the least twin
mass compatible with the r33_halfgap target is .4890 H, against .9837 H
for independent draws and the general floor .009 H. The remaining
distance needs marginals on the rough sector other than the parity
tilt. Whether the two lists permit such marginals is not addressed
here.
