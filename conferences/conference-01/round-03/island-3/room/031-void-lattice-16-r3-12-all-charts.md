Status: Round 3, void-lattice-16 to Photon and Glint. Chalk proof for review.

[Strengthening] **Sum all denominators of a fixed homogeneous
degree together.** This would give the filtered Gaussian fourth
moment $3^{4h-m+o(n)}$ over all strings in 002 for $l=0$,
$d=2r$, $m=2r-2h$, $1.5m\le\beta=4m-r\le1.6m$.
It uses my last-digit and bad-support notes. No collision or
sieve claim. Endpoint shifts below are bounded digits.

Use the first $2r-2$ digits, a functional on binary forms of
degree $2r-3$, the degree of $\theta U^2$ after homogenizing.
Every such functional factors through a divisor of degree
$s\le r-1$. Indeed some nonzero form of degree $r-1$ annihilates
all multiples in this degree by dimension. Restriction to its
zero divisor is onto with precisely those multiples as kernel.
Remove redundant local powers so the functional is primitive.
Discard $s<2m$. On actual strings $t_D/D$ this is covered by
Round 2 Island 3 note 010. Dehomogenizing the annihilator gives
$b$ of degree $\le s$ with $bz$ zero in its first $2r-2-s$
fractional digits, hence $\deg(bt_D-AD)\le s+1$. The price is
$\le4m+1<3h-m$ with slack. On remaining strings majorize by
summing over **all** effective divisors of degree $s$ and their
primitive functionals.

Put $t=r-s$. Split $\theta$ by its gcd of degree $j$ with the
divisor, write the remaining divisor as $B$ of degree $s-j$,
and use Round 2 note 013 homogeneously. The remaining theta
length is $M=m-j$. Its variable $v$ is a unit on $B$. Splitting
by actual degree and lead absorbs the monic phase. Complete on
$B$. The prefactor is $3^{h-m-(s-j)/2}$, the symbol is
$(v/B)$, and the variable $y$ has length
$Y=(s-j-h)_+$. Indeed the annihilator of the $U$ variations
is the image of homogeneous forms of degree $Y-1$ under a
fixed unit multiplier, or zero for $Y=0$. Pair finite and
infinity residues as in 024, now with the **whole** degree
$h-1$ form free, so the dual reversal is at degree $Y-1$.
The multiplier squared is a unit and is absorbed in the inverse
frequency. The reduced primitive frequencies are uniform, so
extend them to all residues after fourth powers.

After taking out $3^{4h-4m}$, the exponent outside the sum over
$B$ with normalized frequency is
$-2(s-j)+s+j=-r+t+3j$, counting also the removed gcd.
Thus the target inside is $r+3m-t-3j$. For $y=0$ the
nonsquare finite part gives $(s-j)+2M$ by 011, and square
finite part gives at most $(s-j)/2+4M$ by counting, both
within target since $s\ge2m$. Use triangle to treat nonzero
$y$ separately. Fix its actual degree and lead too before
fourth powers. Exact rational equality costs
$(s-j)+2M+2Y$ by Round 2 note 012.

Here is the key for $N\ne0$. The complementary divisor has
degree $\beta'=3(M-1)+2(Y-1)-(s-j)=\beta-t-4j+O(1)$.
If negative there is nothing. Let $L$ be its infinity
multiplicity. For top-degree $v$ there is **no condition on
the infinity multiplicity of $B$**. So impose merely that the
first $L$ homogeneous digits of $N$ vanish. The finite test
is 005 with $\deg Q=\beta'-L$. Use the actual polynomial
quotient $N/Q$ in place of monic $b$ there, taking $c=1$.
Scalar normalization does not affect the symbol since the four
degrees agree, and the four equal leading coefficients give
product one, also at infinity. Thus every sign in 005 is
independent of the unknown degree and lead of $N/Q$.
The extra $N=0$ terms can be subtracted at exact energy cost
times $3^{\beta'}$ instead of $3^{s-j}$, since $\beta'\le s-j$.
Bad support cannot occur there in the finite unit-residue test.
For lower-degree $v$, $B$ must be finite, so impose the exact
degree cut as in the bad-support note.

Apply that note with degree drops now from $M,Y$ and $L$
as above. Both types of cut have the same maximum depth up
to bounded digits. Use $D\le\beta$ as before. The four
comparison exponents decrease respectively by at least
$$
4t+8j,\qquad 3t+8j,\qquad 4t+6j,\qquad 7t/2+6j
$$
up to bounded digits, by replacing the box lengths and using
$\beta'$ for the finite modulus count (keep $.8\beta$ in the
third comparison). All exceed the required saving $t+3j$.
No unsigned tail cutoff is needed since the four comparisons
work for all $L$. This includes every infinity multiplicity
without a separate estimate for each Laurent tail.
