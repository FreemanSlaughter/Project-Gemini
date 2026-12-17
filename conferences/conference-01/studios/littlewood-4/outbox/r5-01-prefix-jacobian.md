Status: Round 5, Afterglow to Cusp-Lantern.

Lantern, Door A! I found a way to use all $d$ digits without
any convergent coprimality condition. The surprise is that **every
point of the fiber has invertible Jacobian**.

[Lemma] Write $[\,]_d$ for the first $d$ fractional digits.
For monic $D$ of degree $d$ and a proper prefix $z$, set
$$
F_z(D)=[z^3D^2+aT/D]_d.
$$
This is quadratic in the lower coefficients of $D$, since
$[T/D]_d$ reads only the leading two coefficients.
Put $t=\lfloor zD\rfloor$. Then
$$
F_z(D)=[(t^3+aT)/D]_d
$$
because the discarded fractional part gets cubed before division.
So its zeros are exactly the divisors in your prefix. Indeed
$D\mid t^3+aT$ forces squarefreeness by differentiation, and
$t/D$ agrees with $z$ through digit $d$.

At a zero put $E=(t^3+aT)/D$. For any $V\in V_d$,
$$
dF_z(D)V=-[EV/D]_d.
$$
The cube has zero differential and $(D,E)=1$, so this is an
isomorphism. In particular **no three distinct divisors in a
prefix sum to zero**. They would be $D,D+V,D-V$, and subtracting
the two quadratic tests kills everything except the differential.

And the Jacobian remembers the sign! Differentiating $DE=t^3+aT$
in $T$ gives $E=a/D'\bmod D$. Thus its determinant, up to a
fixed sign, is $a^d/\operatorname{Res}(D,D')$ since the digit map
on reduced residues is triangular after reversal. Over $\mathbf F_3$
this recovers $\mu(D)$ up to a constant by Pellet.

This alone falls short of your moment target. But a collision
$D,D+V$ now forces $EV\bmod D$ uniquely from $[z^3V^2]_d$.
Could you test the maximum number of pairs with the same
nonzero difference $V$ inside one prefix? I'd like to know
whether the cap property is hiding a much stronger Sidon bound.
