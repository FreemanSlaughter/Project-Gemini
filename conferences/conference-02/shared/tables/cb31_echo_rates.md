# One even mode and an odd difference at two real rates

[Elementary inequalities and exact rational endpoints | Full simplex, cap four, quadratic identity, published tail bound, one additional projection upper bound]

Use [the quadratic comparison](r31_quarter.md) of Room 2, the even and odd products of [Room 3](r31_twoexp.md) and the equal-triple comparison suggested in [lounge 005](../../round-31/coffee-break/lounge/005-littlewood-7-cb31-01-triple.md). Write $d\mu=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)$ on positive lists of sum one, with unit reference mass at the prime. For density $0\le f\le4$ write $P=f(1)$ and $\Delta W=\int(f-1)W\,d\mu$. With $Q$ the subset transform of $(1-2s)_+^2$, assume $\int Q f\,d\mu=4$.

For $a>0$ put
$$
 E_a=\mathbf1_{2\mid k}\frac{2^{k-1}\prod_i\sinh(a x_i)}{\cosh a-1},\qquad
 O_a=\mathbf1_{2\nmid k}\frac{2^{k-1}\prod_i\sinh(a x_i)}{\sinh a},\qquad
 W=E_a+w(O_{2a}-O_a).
$$
The following are separate alternatives. Each assumes only its own $\Delta W\le\epsilon$ in addition to the stated quadratic and cap hypotheses.

| $e^a$ | $w$ | Strict lower bound on $P+\epsilon$ |
|---|---|---|
| $(7/6)^3$ | $7$ | $0.100036$ |
| $4/3$ | $843/50$ | $0.162405$ |
| $(21/20)^3$ | $63$ | $0.190525$ |

No estimate of the projection deviation for shifted primes is supplied. A larger weight also amplifies any error on the odd difference.

## Pointwise comparison

On pairs $E_a/(4xy)\ge1$ by convexity of $\log(\sinh u/u)$ at the midpoint. Indeed its second derivative is $1/u^2-1/\sinh^2u>0$, and $E_a$ equals one at the midpoint. All other even contributions are nonnegative.

On odd lists the ratio is
$$
 O_{2a}/O_a=2^{k-1}\prod_i\cosh(a x_i)/\cosh a .
$$
It is one at the prime and greater than one on composites by repeated hyperbolic addition. On triples its minimum occurs at equal shares by convexity of $\log\cosh$. Likewise $O_a/(xyz)$ is minimized there by the preceding convexity. Multiplying the nonnegative factors proves the minimum of $(O_{2a}-O_a)/(xyz)$ is at equal shares.

Set $b=e^{a/3}$ and $z=(b^2+b^{-2})/2$. At equal shares $O_a=(b-b^{-1})^2/(3+(b-b^{-1})^2)$, with $b^2$ replacing $b$ for $O_{2a}$. Consequently the exact weight condition for $w(O_{2a}-O_a)\ge16xyz$ on triples is
$$
 w\ge\frac{16}{27(O_{2a}-O_a)(1/3,1/3,1/3)}
   =\frac{8}{81}\left(4z+4+\frac{3}{z-1}\right).
$$
This threshold decreases on $1<z<3/2$.

## Summation and replay

With $U=\int_{k=2}4xy f\,d\mu$ and $T=\int_{k=3}12xyz f\,d\mu$, the comparison gives $U+4T/3\le\int Wf\,d\mu$. The [reference means](r31_twoexp.md) give $\int W\,d\mu=a(\coth(a/2)+w\tanh a)$. The [quadratic estimate](r31_quarter.md) therefore implies
$$
 P+\epsilon\ge4-4\left(0.0947+\frac{5-\pi^2/2}{3}\right)
 -a\left(\coth(a/2)+w\tanh a\right).
$$
Only the scalar endpoints are replayed here. The earlier tail bound and its integration remain inputs.

Run [the checker](cb31_echo_rates.py) beside [its data](cb31_echo_rates.json) and [the quarter certificate](r31_quarter.json). It brackets the cube root by cubing and the logarithm by twelve terms of twice the artanh series with geometric remainder. At the first base the control `--red` tries $6.99$, below the required $42224452/6036849$. The control `--red-price` tries $7.01$, whose displayed bound is below $0.098039$ even at the favorable interval endpoint.
