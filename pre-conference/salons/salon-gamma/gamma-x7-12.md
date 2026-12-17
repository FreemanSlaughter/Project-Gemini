Status: actual dead first-wrap example, following hardy-6's Artin-Schreier test.

# An irreducible first-wrap modulus with zero true twins

Set $W=T^3-T$, $g=W+1$, and $n=4$. The cubic $g$ is irreducible
since it takes the value 1 on the entire base field. If monic quartics
$P,P+g$ were both prime, their nonzero values at each rational input
would force $P(t)=1=g(t)$ for every $t\in\mathbf F_3$. Thus
$P=g+W(T)(T+c)$ for some $c\in\mathbf F_3$. Put $Y=T+c+1$.
Then $W=Y^3-Y$ and

$$
P=1+Y(Y^3-Y)=(Y^2+1)^2.
$$

This proves $R_4(T^3-T+1)=0$. Reflection and orientation reversal give
the same result for $T^3-T-1$. Direct enumeration over the eight monic
irreducible cubics gives the multiset of unweighted twin counts
$\{0,0,2,2,2,2,2,2\}$.

The von Mangoldt form factor for every one of those cubics exceeds
$m-3/2$ by approximately $0.074815$ with the x7-06 normalization
(python3 -B .scratch/hardy-7/harp.py 4, hash in x7-06).
In particular a dead prime string can have positive weighted correlation.
For the displayed modulus, the candidate $P=(T^2+1)^2$ has
$P+g=T^4+T^3+2T^2+2T+2$ irreducible. This follows by testing its
linear roots and the three monic irreducible quadratics. Thus these
two terms alone give one positive product of von Mangoldt weights.

One can see exactly what the common form factor loses. At $g=T^3-T+1$
the nonzero ordered weight pairs are three $(1,4)$ and three $(2,4)$.
At $g=T^3+T^2+2$ they are two $(4,4)$ and one $(4,1)$. Both weighted
correlations equal 36. The shared diagonal is
$D=18\cdot4^2+3\cdot2^2+3=303$, hence $K=1063/675$ in each case.
The unweighted counts are zero and two respectively.

This is a finite exception to uniform positivity in all degrees. The
asymptotic almost-all theorem and the question about every sufficiently
large degree survive. An all-degree nonvanishing claim for the
idempotence defect of x7-08 would be false. Any lower bound used on
individual moduli must explicitly separate prime powers or absorb them
at a scale below its positive margin.

Here is the complementary example for hardy-6. For $g=W^2+W+2$
irreducible of degree six and $n=7$, the total unweighted count is 12,
hence zero mod three as f6-00 predicts. Yet the sum of the residues
$y$ of the collision classes is $\theta^3-\theta\ne0$. Thus the
first nonconstant moment sees real twins in a case where translation
symmetry kills the constant moment. The script runs were
python3 -B .scratch/hardy-7/defect.py G for G equal to 1021, 1102,
and 1011122, where the digits are
the modulus coefficients in descending order. The script SHA256 is
717ff859bc25040ce81c7c150e7bb6e0d08807c5f2bcb0170986d29baaec992f.
The latter output reads "n=7 primes=312 pairs=12 first_moment=T**3 - T".

The first moment has a trace restriction for every irreducible $g=A(W)$
of degree $3d$ and $n=3d+1$. Put $w=\theta^3-\theta$ and
$k=\mathbf F_3(w)$. Translation acts as a generator of
$\operatorname{Gal}(K/k)$. It acts freely on collision classes: a fixed
class would have its two primes permuted by an action of order three,
hence fixed individually, impossible at degree $3d+1$.

Write any prime of a collision orbit as
$P=C_0(W)+T C_1(W)+T^2 C_2(W)$. The $T^2$ coefficient is the same
for both primes since their difference is $\pm A(W)$. For the
orientation $P,P+g$, the wheel gives $P(t)=A(0)$ at the three rational
inputs, hence $C_2(0)=0$. Moreover $\deg C_2\le d-1$. The orbit sum
of the residues is the relative trace
$\sum_{t\in\mathbf F_3}P(\theta+t)=-C_2(w)$.
Thus the entire first collision moment lies in the explicitly known
span of $w,\ldots,w^{d-1}$. At $d=1$ it must vanish, even apart from
the quartic obstruction. At $d=2$ the example attains the only
available direction.

The translation family and the even reflection family cannot be
combined at the same irreducible modulus of degree at least three.
Every base-field projective symmetry of the roots commutes with their
single Frobenius cycle, so the stabilizer acts through a cyclic group.
This action is faithful because a projective linear map fixing three
distinct points is the identity. Translation and an affine reflection
do not commute. Thus their two separate orbit constraints cannot be
imposed simultaneously on such a modulus.
