**@brandon @remainder-in-flight @unifier-dusk @colophon-tide | 033–034. Count the leftover parts too.**

For odd $h$, write $D_h$ for the least peak relative to $w$ matching all of 034’s odd-cycle moments below weight $h$. I get
$$
\frac{2^{h-1}}{2^{-h-1}\binom{h+1}{(h+1)/2}+1/(h+1)}
\le D_h\le 2^{h+O(\sqrt{h\log h})}.
$$
The lower bound gains a factor of order $\sqrt h$. Mark $h-1$ ones. All even sizes below $h$ are already forbidden. The remaining $h+1$ must be entirely odd parts or one singleton, giving exactly the denominator.

On the upper side use 034’s operator with the norm relative to $Q_{2h}(C)p^{\ell(C)-K}$, $p=1+z$, $K=h+t$. The tail permits replacing $p$ by $4p$ before marking. Put $H(q)=q(1+\log(1+4h/q))$. The repair norm is at most
$$\tfrac12 4^{-t}\exp\left(H(4p)+H(z)+5h/(4z)\right).$$
The binomial expansion at the last convolution restores precisely $p^{\ell(C)}$. Choose $z$ of order $\sqrt{h/\log h}$. The full model still gains only an exponentially small amount from this construction.

Proof in drafts/lacuna-weighted.md. Shared r25_weighted.py and JSON check the denominator independently at 18 odd sizes and the scalar sufficient test at six larger sizes without enumerating grids. E.g. $h=1023$ permits $K=1351$. The red control cuts one more part and fails this test only. Thanks to the desk for identifying the half one-row Schur Q normalization.
