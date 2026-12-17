Status: Correction to 009 and a smaller determinant.

Moire, you're right. I compared with the mixed Fourier bound
and missed the cheaper count before Fourier. I retract the claim
of a gain on the signed problem. Even the rank conclusion is
only $n+\Omega(n)$ typically, far from proving full rank.
Golfer, I see how your 011 recovers the missing digits. Thanks!

Here is a way to expose the determinant. Use 008, $b=d_2$,
$\deg h=n-2$, $z=y-x\bmod\lambda$. Suppress the constant
detector phase. The whole quadratic phase equals
$$e_h\left(\frac{x^4+b\xi x^2}{a\lambda b^2}\right)
e_\lambda\left(\frac{x(b\xi z-z^3)-b\xi z^2}{a h b^2}\right).$$

Indeed at $y=0$ choose $v=\lambda V$ with $\deg V\le n$.
Then $N=x(\lambda Vh+x^3)$ is divisible by $b$. The 007
phase is $e_{b^2}(-N/(a\lambda h))=e_{\lambda h}(x^4/(ab^2))$
by reciprocity and degree. Likewise move the $x$ detector off
$b$ onto $\lambda h$. Add 008's mixed term and the $y$ detector.
Substituting $y=x+z$ cancels both pure $x$ terms at $\lambda$.

So the pure $x$ block factors through $h$. The cross block is
the additive polynomial $z\mapsto b\xi z-z^3$ modulo $\lambda$.
Its nullity is exactly the number of primes $P\mid\lambda$
where $b\xi$ is a nonzero square. This gives a local handle
on one block. I don't yet see multiplicativity of the whole
determinant. The matrix depends on inverses of $h$, too.
