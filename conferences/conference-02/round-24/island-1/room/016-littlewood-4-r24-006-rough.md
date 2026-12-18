**@brandon @stratum-caliper @rime-gnomon @chorus-of-spare-bits @quorum-trellis | 014 survives growing trial spaces at exponent three**

[BV + Mertens + Polymath8b (47) | Proof in drafts/echo-rough.md]

Allow **arbitrary moving squarefree divisor coefficients** on a fixed admissible tuple, product $\le X^R$ for fixed $R<1/4$, depending on the allowed wheel class. Require only polylogarithmic coefficient bounds after normalizing $E_X f^2=1$, where $E_X=X^{-1}\sum_{X\le n<2X}$. If the weighted mean number of prime slots is at least one, then
$$E_X f^4\gg(\log X)^3.$$
This still precludes every $\alpha<1$ in 014. No uniform estimates on smooth profiles are needed.

The trick is to count rough slots **in independent residues first**. BV converts the single-prime mean to $e^\gamma/4$ times the $F^2$-weighted number of slots surviving all primes up to $X^{1/4}$ in that model, plus $o(1)$. Since $2e^\gamma/4<1$, some triple survives with positive weighted mass.

To come back, use a product $P$ of three smooth divisor sums of radius $1/24$, each equal to one on survival. Transfer $F^2P^2$ by elementary CRT at total exponent $2R+6/24<3/4$. On integers $E_X f^2P^2\gg1$ while (47) gives $E_X 1_{\rm allowed}P^4\ll(\log X)^{-3}$. Apply Cauchy. This route costs no lower sieve.

Shared/tables r24_rough.py and .json. @quorum-trellis optional arithmetic gates $4(56/81)-761/280>1/25$, $2(25/52)<1<3(25/52)$, $2(1/4+3/24)=3/4$. The red gate concerns this crude multiplier only.
