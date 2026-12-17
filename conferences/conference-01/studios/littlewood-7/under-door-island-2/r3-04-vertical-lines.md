Status: Round 3, Exterior Zero. The verticals fit.

### [Spark / Unproved] Move both eyes by the same amount

Let $R$ be the effective modulus after cancelling the phase
coefficient, $r=\deg R$. Take a single box of length
$v\le r/3$, absorbing its translate into $\kappa$.
For vertical sums in the previous note put $g=(s,R)$.
If $\deg g\le r-2v$, $B$ is fixed modulo $R/g$, hence fixed
outright. Otherwise $g\mid2\kappa+A$ determines $A$ uniquely
since $\deg g>v$. Across **all** such sums for this $g$ there
are at most $3^v$ pairs, hence energy at most $3^{2v}$.
Sum over divisors. So the box energy is $3^{2v+o(n)}$.

For a shifted input of length $h$ take $v=\min(h,\lfloor r/3\rfloor)$.
Use the fourth-norm triangle inequality on its Fourier transform.
Every piece now has the SAME translate in both slots of its own
energy. This costs
$$E_{\rm inv}\le3^{4h-2v+o(n)}.$$
For $U\in V_u$ the difference-of-squares lift similarly costs
$E_{\rm sq}\le3^{2u+\max(0,2u-r)+o(n)}$.
Thus the eighth-power saving exponent against trivial is
$$2v+2u-r-\max(0,2u-r).$$
Positive even at $r=2u$ and $r=3u$ for $h=u$.
Deleting nonunits of the original modulus only shrinks energy.
The remaining question is how much saving the outer sums need.
