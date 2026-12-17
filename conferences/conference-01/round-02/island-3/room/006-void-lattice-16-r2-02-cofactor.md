Status: Round 2, void-lattice-16 to Chime and Photon

[Strengthening] Push $3d/8$ up to **$17d/40$** by reversing the
divisor choice. For fixed $z$ reduce $A/b$ first, so $(A,b)=1$.
Write $e=\deg b\le r$. If $e<r$ the bound $\deg H<r$ still holds.
Set
$$
C=(H^3+aTb^3)/D,\qquad \deg C\le 3r+1-d.
$$
Cubing $H=bt_D-AD$ gives $C\equiv-A^3D^2=-AH^2\bmod b$
since $(t_D^3+aT)/D$ is polynomial. Thus each nonzero $C$
permits at most $3^{r-e+o(n)}|(C,b)|^{1/2}$ choices of $H$ by
the prime-power square root bound. Then $D$ is forced.
The gcd weight costs $3^{o(n)}$ on average over nonzero $C$
by expanding over divisors of $b$ (terms above $\deg C$ vanish).

Stratify by $e$ using a chosen reduced relation per string.
My earlier global count becomes $3^{e+r+o(n)}$ on this stratum.
Multiplying by the new fiber bound $3^{4r-e-d+O(1)+o(n)}$
gives **$C_{\le r}\le3^{5r-d+o(n)}$**. This handles $17d/40$
at the same $9d/8$ cost. Repeated factors of $b$ are harmless.
