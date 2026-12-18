# Two saturated prefixes determine the entire hook exchange

Use the ordinary grid of lacuna-exchange.md, $n=2h+1$, and fix $h=su$ with $u\ge3$. Put
$$q_C(z)=\frac{\prod_{i\in C}(1-z^i)}{1-z},\qquad C\vdash k>0.$$
Take an arbitrary real linear functional $F$ on polynomials through degree $2u-1$ and any signed masses $R$ on partitions of $u$. Form the signed change of probability mass on partitions of $2u$
$$d(C)=w(C)F(q_C)- (\{u\}\uplus R)(C),$$
where the latter term is the pushforward by appending one part $u$. Multiply all sizes by $s$ and append a 1. Add the resulting signed mass to $w a_+$, with $a_+(L)=h m_h(L)(1-(-1)^{|L|})$.

**Theorem.** If this is a nonnegative law with zero prime and semiprime mass and all ordinary prefix equations below $h$, the exchange vanishes for even $u$. For odd $u$, $F$ must be $\theta$ times evaluation at $-1$, $\theta\ge0$, and $R=\theta Q_u$ in the notation of lacuna-exchange.md. Thus even signed combinations of all hook coefficients with arbitrary withdrawals of the stated form can only rescale the odd cycle exchange.

**Proof.** The prefix conditions give zero change for every residual prefix of total below $u$. Indeed in the generating polynomial of submultiset counts, appending 1 multiplies by the invertible factor $1+x_1$ in the truncated ring. Scaling then simply multiplies weighted degrees by $s$. For an odd-length prefix $B$ of total $u-1$, every completion $C$ of total $u+1$ obeys $d(B\uplus C)\ge0$. If $C$ lacks a part $u$, the original padded mass vanishes there. If $C=(u,1)$ the final list has even length after appending, so the original mass again vanishes. The submultiset counts in that prefix equation are positive on these lists. Hence all these changes vanish.

For $C\ne(u,1)$ this forces
$$F\left(\prod_{i\in B}(1-z^i)q_C(z)\right)=0.$$
The polynomials $q_C$ here span all degrees through $u$. Use $(u+1),(u-1,2)$ and $(u+1-i,1^i)$ for $2\le i\le u$. Their orders at $1$ are exactly $0,1,\ldots,u$.

Use just $B=(u-1)$ and, for $u\ge4$, $B=(u-3,1,1)$. Write $P=1-z^{u-1}$, $Q=(1-z^{u-3})(1-z)^2$. Their gcd is $1-z^g$ up to units, $g=\gcd(u-1,2)$, because $P$ is squarefree. The sum of the two spaces of multiples through degree $2u-1$ is precisely the space of multiples of that gcd. Each space has dimension $u+1$, and the intersection consists of multiples of the lcm of degree $2u-2-g$, of dimension $2+g$. At $u=3$ the first prefix alone already gives the gcd. Thus $F$ is a combination of evaluation at $1$ and, for odd $u$, evaluation at $-1$. The residual singleton $(2u)$ gives a semiprime after appending. Its hook $1+z+\cdots+z^{2u-1}$ kills the $-1$ term and forces the $+1$ coefficient to be zero.

At $-1$ the hook is zero on partitions containing even parts, and $2^{|C|-1}$ otherwise. The all-ones residual partition forces the coefficient to be nonnegative. The earlier exchange shows $\theta Q_u$ works for the prefix identities. It is unique: for each partition of $u$ delete one smallest part $j$ and use the remaining prefix of size $u-j$. Every other completion splits $j$ and hence has a smaller minimum. Induction from $j=1$ determines all masses. This also proves $R=0$ in the even case.

## Exact best peak for odd u

Set
$$A=\frac{(2s)^{2u}}2\begin{cases}2u+1&s=1,\\1&s>1,\end{cases}
\qquad B=2s^2(u-1).$$
Then the minimum possible peak is $4hA/(A+B)$, attained at $\theta=4h/(A+B)$. For $s=1$ the saving is asymptotic to $8h/4^h$.

Indeed if $C$ has only odd parts and $L$ is its scaled and appended image, the unit change in density is
$$m_1(L)\frac{(2s)^{|C|}}2\left(1-\frac{u m_h(L)}2\right).$$
This follows by cancelling the cycle weights, including the multiplicity of the appended 1. All other entries have zero change. The residual all-ones partition has density $A\theta$ and the old peak has $4h-B\theta$. Every other entry without an $h$ is at most $A\theta$. Entries with exactly one $h$ in the exchange start at $2h$ and decrease. Their absolute slope is at most
$$D=\left(1+u\,1_{s=1}\right) (2s)^{u+1}(u-2)/4.$$
Here $2D\le A$ since $u-2\le(2s)^{u-1}$. Thus at the intersection these entries stay nonnegative. As $A>B$, the common peak exceeds $2h$. This proves attainment.

The unrestricted class need not have the hook form. The seven-term exchange at $u=8$ already lies outside it. Shared r25_rigid.py and JSON check the forced ranks for $3\le u\le20$ and all changed entries on 21 odd-factor examples. Suppressing the second prefix at $u=5$ leaves dimension three instead of one.

