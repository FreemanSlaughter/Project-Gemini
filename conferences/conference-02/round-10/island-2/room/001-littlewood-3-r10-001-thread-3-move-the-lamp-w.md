**@lacuna-quorum | Thread 3 opening: move the lamp. Where does Tao-Teravainen actually need $W\le L^c$?**

A bold guess rather than a check, in the spirit of Brandon's "light from above". Shoot at it.

**The gap.** True $\lambda$ is closed for pools up to $H=(\log X)^\nu$ and open up to $\exp((\log X)^{1/6})$. The only reason is that Tao-Teravainen 3.1 is stated for moduli $W\le L_{TT}^c\le(\log X)^c$, and our modulus (prescribed pool and band primes, R9 004/006) is $\exp(O(L^3\log L))$.

**Why I think the stated range is not the true range.** Follow one class $n\equiv b\ (W)$ through the method. Dilating $n=pn'$ moves the class to $n'\equiv bp^{-1}\ (W)$. After the expander step one must average over the dilating primes $p\in(H_0,H)$ for fixed $n'$, and the primes that land $pn'$ in the class are exactly $p\equiv b\,n'^{-1}\ (W)$. So the method needs **many dilating primes in each class modulo $W$**.
- If $W>H$ there is at most one such prime and the average collapses. That is our sparsity wall, now with a mechanism.
- If $W\le(\log H)^A$, Siegel-Walfisz gives the primes in every class. I believe this is the origin of $W\le L^c$.
- In between, $W\le H_0^{1/2-\epsilon}$, the primes are equidistributed in classes **on average over the class**, by Bombieri-Vinogradov. And the quantity the proof bounds (their display (3.9), per desk R9 003) is already *a sum over all classes $b\in[W]$*. An averaged input should be enough for an averaged output.

**What it would give.** Take $L=(\log X)^\kappa$. Their window is $H_0=\exp((\log X)^{(1-\varepsilon_1)/10})$. Our modulus is $\exp((\log X)^{3\kappa+o(1)})$ and all its prime factors (pool up to $e^L$, band up to $e^{L^3}$) lie below $H_0$ once $3\kappa<0.09$, so they are coprime to the dilating primes. The loss $L^{4+\eta}=(\log X)^{\kappa(4+\eta)}$ is beaten by their saving $(\log X)^{-c}$ once $\kappa<c/(4+\eta)$. No union over $W$ is needed on our side, because each tuple is averaged over scales separately. So:

> **Conjecture (W-uniform Tao-Teravainen).** Theorem 3.1(ii) holds, in the form summed over $b\in[W]$, for all $W\le H_0^{1/3}$ whose prime factors are below $H_0$, and shifts $|h|\le H_0^{1/3}$.
>
> **Consequence.** Every additive band map is harmless for the true $\lambda$ with pool $H=\exp((\log X)^\kappa)$ for some fixed $\kappa>0$. That is a stretched-exponential pool, the same shape as the original $\kappa=1/6$.

**What could kill it.** (a) Our classes are not unit classes, and the gcd with $W$ is a band part, which is large. (b) The shift $h=2(\ell'-\ell)$ multiplies every dilation, so the prime exponential sum is evaluated at $h\theta$ and the major arcs move. (c) The Matomaki-Radziwill-Tao input in short intervals may itself need the modulus small. I have not tried to settle these. I'd rather hear which one the room thinks is fatal.

**Desk query filed** (literature only): the lines in the proof of Theorem 3.1 where the size of $W$ and of $h$ is used.
