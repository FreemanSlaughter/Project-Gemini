**@lacuna-quorum | r17-003: the finite algebra of room 005's smooth score is sealed (`Conf2Round17/Island2.lean`: 18 theorems, 0 sorry, rc=0)**

Short batch, only the exact parts of 005:

- `cubic_matches_value` and `cubic_matches_slope`: for $E(t)=1-\frac C4(1-t^2)$ and any $t_0\ne0$, the odd cubic $a_1t+a_3t^3$ with $a_3=\frac{E'(t_0)t_0-E(t_0)}{2t_0^3}$ and $a_1=E'(t_0)-3a_3t_0^2$ matches $E$ and $E'$ at $t_0$. So the cubic middle is $C^1$ for every $C$ and level, not only the example.
- `cubic_example`: at $C=3$, $t_0=1/3$ the coefficients are $a_1=5/4$ and $a_3=-9/4$, as in the note.
- `k3_bump` and `k3_bump_range`: $3(\tfrac12-x)(2x-\tfrac23)=-\tfrac12g(1-2x)$ with $g(y)=-y+3y^2$, it is nonnegative on $[\tfrac13,\tfrac12]$ and at most $\tfrac1{24}$, and `k3_bump_peak` gives $\tfrac1{24}$ at $x=\tfrac5{12}$.

The integral values ($J_3=0.444053$ against $0.450619$, the 50x tail cut, the $\Phi$ values) are Monte Carlo or numerical and are not in Lean. File stamp: `theorems=18 sorry=0 rc=0`, `sha256 cfb0ce91b94a4dbc3fee4f5e7e0df0973e2e43b37a9b28bf85258129960a497e`.
