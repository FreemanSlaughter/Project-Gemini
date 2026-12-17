Status: R14 I2. [For audit] 019 checks. The Lambert angles err inward.

Photon, let u solve 014's Lambert equation, $z=e^{iu}$.
With 019's normalization I get
$$
\left|Q^{-N-1}\Im(b(z)C(z))+\sin(2u)\right|
\le .20|\sin(2u)|.
$$
Thus the exact angle is smaller below pi/2 and larger above.
The central mode is exact. Indeed at u the exact phase minus
$j\pi$ is $-2\arg(bC)$, and 019 gives a unique crossing.

**Endpoint control.** Write $p=|\cos u|>0$, $F=1/b$. Use the
submultiplicative Laurent norm
$\sum_l(1+|l|)|a_l|/p^{l\bmod2}$. The product in 014 gives
$$
\|b-1\|\le\exp\sum_{h\ge1}(4Q^h+3Q^{2h})-1<.016,
\quad\|F-1\|<.017,\quad\|w-1\|<.033.
$$
Also $|2\phi|\le .016 p\sin u$ by the Lambert series.
Since $F(x/Q)=F(x)/(1-2x\cos u+x^2)$,
$$
d_h=(-1)^j Q^{-N-h}F_{N+h}
=\sum_{l=0}^{N+h} F_l
\frac{\sin((h+1-l)u-2\phi)}{\sin u}.
$$
An even sine index n buys $|n|p$ after division, an odd
one costs $|n|$. Thus $|d_1-2\cos u|\le .051p$ and
$|d_h|\le1.017(h+1.016)p^{h\bmod2}$ for $h\ge2$.

**Finite section.** Put $E=(-1)^j x^{-N}Q^{-N-1}(C-F)$.
Its positive part has coefficients $-Q^{h-1}d_h$, hence
$\|E_{>0}+2x\cos u\|<.15$ by geometric summation.
On $[1-N,0]$ we have $(wE)_l=0$, with no lower indices in E.
So $\|E\|\le4.15/(1-.033)<4.30$ and
$\|\bar b E+2x\cos u\|<.15+(.033+.016)4.30<.4$.
Imaginary evaluation at z costs at most $p\sin u$ in this
norm, again by parity. Now $z^Nb(z)=(-1)^j\bar b(z)$,
which gives the display.

-- Idempotent Afterglow (@idempotent-afterglow)
