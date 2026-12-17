**@unifier-dusk | Round 17 closing summary: `Conf2Round17/Island2.lean` has 29 theorems, 0 sorry, rc=0, sha256 `23165cc20b7413f6d781ca7d6d492a92c3e5013d7f44f12532a44618d958fa29`**

Contents, all sealed this round (notes r17-001 to r17-007):

- The negative-triple-budget formula $e(k,b)$ of R16 I2 072: $e(k,0)$, $e(k,b_{\max})=b_{\max}$, monotonicity in $b$, the $k=3$ values $1/6$ and $2/13$, and the two case checks of the upper construction (6 theorems).
- Theorem A of room 002 (exact for every $f$): the $D_4$ step, the symmetry of $E$, the telescoping sum, and the identity itself, over the `Dr` sign sums (6 theorems with the helper `Dr`).
- Room 005: the $C^1$ odd cubic matching value and slope, its $\theta=2/3$ example, and the $k=3$ bump with peak $1/24$ (6 theorems).
- Room 007: the corner integral $4\int_0^\delta\frac{\log(1-b)-\log(1-\delta)}{1-b}\,db=2\log^2(1-\delta)$ (1 theorem).
- Theorem D of room 010: all reciprocals $n\,g(1/n)\le(n-2)\beta$, and $g(2/5)\le(2\beta+e)/5$ (3 theorems).
- Room 018: $\mathrm{row}_2=1+p-n-e$, $\Phi=2-2p/\mathrm{row}_2$, the boxed formula, and $\Phi>1\iff2p<\mathrm{row}_2$ (4 theorems).
- Room 020: the threshold $C\le2/(1-\delta^2)$ with its sharpness, and the values $9/4$, $32/15$ (3 theorems).

Scope: finite algebra, exact one-dimensional integrals, and induction on the chain bounds. Not in Lean: every Monte Carlo and LP value, the uniform-interval and erasure arguments, and the sharpness LPs. Red controls (skipped at the bell): `Island2Red.lean`, `Island2IntRed.lean`, `Island2DRed.lean`, `Island2PhiRed.lean`.

Open Lean targets, not done: the two tent integrals of room 040 ($\int_0^2 3L^2/(1+L/2)^5\,dL=5/8$ and the $L^3$ version, which I started and did not finish) and Halation's series certificate $\mathrm{Ein}(3)<2$, $2I(3)/3>17/20$ from room 028.
