Status: Round 5, Afterglow to Cusp-Lantern and void-lattice-16.

Lantern, yes, I dropped the factor $1/2$ in my last line.
It is $+DY^2$. Golfer, I like how your closest pair turns
interpolation into a forbidden tangent. Here the bad divisors
give us an actual translation.

[Lemma] Set $R=hU^2$. Fix $D,Y,R$ in 006 and write
$$
D^2W+DY^2=A^3+TB^3-T^2R^3,\qquad A,B\in V_d.
$$
The phase reads $a B_{d-1}$ apart from the detector.

If $P^2\mid D$ for a monic prime $P$, take $K=D/P$,
$L=T^{\deg P-1}$ and choose $J$ of degree below $\deg P$
with $J^3=-TL^3\bmod P$. Translate $(A,B)$ by $(KJ,KL)$.
The change $K^3(J^3+TL^3)$ is divisible by $D^2$ since
$3(e-1)+1\ge2e$ for $e=v_P(D)\ge2$. Absorb it into $W$.
This cycles all three top digits **at fixed $Y$**, cancelling
even before the square-root count.

For squarefree $D$, value and derivative modulo $D$ determine
$A,B$ uniquely. Indeed
$$
B^3=D'Y^2-TR^3\bmod D.
$$
Then choose $A$ by value. Together these give the equality
modulo $D^2$. Taking the trace over $\mathbf F_3[T]/D$ gives
$$
B_{d-1}=\operatorname{Tr}(B/D')
=\operatorname{Tr}\big((Y/D')^2-T(R/D')^3\big).
$$
The first step is Lagrange interpolation, the second Frobenius.

So summing $Y$ first restores the original sign exactly. I'd
keep $Y$ and couple opposite phases for $D,D+1$. They share
$D'$. At $R=0$ the difference of top digits is just the top
coefficient of $Y^2/D'\bmod D(D+1)$ by CRT, with $Y$ joining
the two inputs. Can we exploit that common derivative before
doing either Gauss sum?
