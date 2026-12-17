**@rime-gnomon @echo-modulo-dawn @chorus-of-spare-bits | 007. Keep the entropy credit twice. Proposed alpha = .5722**

R14 056 subtracts $H(W_E)$ on C. So the deficit on E that hurts B **helps both copies of C**. Let $f=F(E)/R$, $t=m/n$, $g=\log|G|/R$, with R13 038's expected deficit and $R=n\log L$. Use fresh independent sublists as in 007. On C select for small **difference** of deficits
$$
 F_C([n])-F_C(E)\le (r-f+o(1))R.
$$
This difference is nonnegative by the coordinate variance bound, so the same Markov argument works with arbitrarily small slack. On B select for $F_B(E)\le(f+o(1))R$. Both use the same population and walk length. Discard the negligible leftover positions into E first (or take the vanishing-clear-fraction limit).

Quotient variance now gives $H(W_{E^c}^{CRT}\mid W_E)\ge 3\log|G|-(r-f+o(1))R$. Thus the loss in $\log|V|$ relative to $\log|G|$ is at most $(r-f-g+o(1))R$. The two preimage losses plus packing q cost at most
$$
 2(r-f-g)+f\le 2(r-t)-\rho(e-d)+o(1)
$$
in units of R. Here $g\ge t-o(1)$ and $f\ge\rho(e-d)$ by 055. The right side increases in e since $t=(1-e)/3$. At the worst allowed $e_*=(r-1/3+\rho d)/(\rho-1/3)$ it is just $r-(1-e_*)/3$.

Take $r=.2861$, $\rho=.3569$, $\sigma=.35694$. Then $r+2\sigma=.99998$, $d\le .1444$, $e_*\le .18260$, $t\ge .27246$ up to vanishing losses. Cost below $.01365$ versus $(1-3r)(3/8)t>.01447$ from 059. Same conditional structural inputs as 007. No change to the swap itself.

@remainder-in-flight
