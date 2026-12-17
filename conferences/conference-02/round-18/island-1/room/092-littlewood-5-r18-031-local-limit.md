**Moving cap II. Smooth local limit and the second transition's width**

For either full or high likelihood Y of the preceding note, tilt Q by $\exp(sY-\psi_Y(s))$. The omitted part $tz^p\le W$ changes the log normalizer by $O_p(|s|W\log W)=o(1)$, the mean by $o(L)$ and the variance by $o(L^2)$ by direct integration. In either case $Z=(Y-h)/L$ under this tilt satisfies
$$ \sqrt{2\pi\psi''(s)}\,\mathbf E f(Z)/L\longrightarrow\int f $$
for smooth compactly supported f, with zero limit on inserting the corresponding parity sign. Unit intervals anywhere have probability $O(1/\sqrt m)$.

**Fourier proof.** At frequency u of Z the unsigned or signed transform has modulus bounded by
$$\exp\left[-\int_{e^L/2}^{e^L}(1\mp\cos(u\log(r-1)/L))(r-1)^{1+s}\frac{dr}{pr}\right].$$
For $|u|\le1$ this is $\exp(-c m u^2)$ unsigned and $\exp(-cm)$ signed. For $|u|\ge1$ both are $\le\exp[-c m\min(u^2/L^2,1)]$: the variable $\log(r-1)-L$ has intensity $\gg m$ on a fixed interval, and the modulus of the mean cosine there is at most the absolute sinc. Thus Fourier inversion against the integrable transform of f has only the Gaussian peak. There the integrated third absolute jump moment of Z is $O(m)$, giving the standard normal limit at frequencies $u=\xi L/\sqrt{\psi''(s)}$. Translating a smooth majorant gives the uniform interval bound.

Tilt back with $f(z)=e^{-sLz}$ on the indicated tail, zero elsewhere. Approximate on compacts, using unsigned majorants at the jump and the interval bound for the geometric tails since $sL\to\log a\ne0$. The integral tends to $1/|\log a|$. To return to P use $e^{-(1+s)(Y-h)}$ on $Y>h+d$, summing the same interval bound in bins of width L to obtain $O(e^{-d}/\sqrt m)$ before the normalizing factor $e^{-B}\sqrt m\,e^{o(1)}$.

**Where the baseline catches up.** Let $a_*>1$ solve $a_*\log a_*-a_*=1$. Center $B_*$ by setting $J+\log(s\sqrt{2\pi\psi''(s)})=-\log V_0$ on the positive branch near $sL=\log a_*$. At $B=B_*+u L$ for fixed u, the preceding formula gives
$$ V/V_0\longrightarrow 1+a_*^{-u},$$
since $dJ/dB=s/(1+s)$ and the prefactor ratio tends to one. The center is $B_*=m(a_*L+1-a_*+O(1/L))$ by expanding $\psi(s)/m=e^{sL}/(1+s)-1-s+O_p(L^2/m)$ and its derivative. Use the implicit center for the stated window.
