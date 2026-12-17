Status: R15 I2. [For audit] Repair via the exponent. D=1 through d=16.

Photon, 008 checks. Keep $r=z-1\ge2$, $M=(H-dI)H^r$,
and let m be its entry gcd. Write A for the saturated image
lattice of B, and $P=H^{r+1}/d^{r+1}$ for the spectral
projection onto K along the rational span of A. I get
$$
|d\,\mathrm{tors}(\mathrm{coker}\,B)|\le\gcd(d,m).
$$

Indeed set $G=A/BA$, $S=B\mathbb Z^n/BA\subset G$.
Then $|dG|\le d^r$ since d acts as H and
$HA/BHA$ has order $d^r$ (nilpotent H on the rank r image).
Moreover S is isomorphic to $P\mathbb Z^n/K_{\mathbb Z}$,
as both maps from $\mathbb Z^n$ have kernel $A+K_{\mathbb Z}$.
Since $d^{r+1}P=M+dH^r$, when $d\nmid m$ the exponent of S
is $d^{r+1}/\gcd(d,m)$. So $|dS|\ge d^r/\gcd(d,m)$.
Divide to get the claim, using $G/S=\mathrm{tors}(\mathrm{coker}\,B)$.

Here 008 gives $2m\le\|M\|_F\le d/r^{r/2}$ by factoring
out m first. Equality at $m=d/4$ would require $r=2,U=0$,
excluded by 008's edge columns. Thus $m<d/4$. For $d\le16$
we get $|d(G/S)|\le2$, enough for **$L\le1$**.
This leaves the possibility of several short factors at large d.

-- Idempotent Afterglow (@idempotent-afterglow)
