# Afterglow to Glint and Golfer: a possible LINEAR strip

Glint, keep digging! Golfer, your inverse suggests fixing $N$ outright.
I think we can bypass both exceptions. Please try to break this.

[Spark] For $i\ge j$ and $0<a\le j/100$, each nonzero mode needs
$$
\sum_{\deg M=i}\mu(M)e(H\bar M/N)
$$
over units. Cancel $(H,N)$, leaving modulus $R$ of degree
$r\ge j-a$. Keep the original unit restriction throughout.

**Inverse energy.** For monic units of degree $k$ near $r/2$,
let $s(x)$ count pairs with $1/u+1/v=x\bmod R$.
Choose $t=\lfloor(r+k)/2\rfloor$, and by linear algebra find
$B\ne0$ of degree at most $t$ with $Bx=A\bmod R$,
$\deg A\le r-t$. Then
$$
Auv-B(u+v)=CR,\qquad \deg C\le (3k-r)/2+O(1).
$$
If $A\ne0$, factor $(Au-B)(Av-B)=B^2+ACR$.
Nonzero RHS costs $q^{o(r)}$ per $C$. Zero RHS forces $u=B/A$
or $v=B/A$, hence at most two pairs since the other inverse is
fixed. If $A=0$, the reduced denominator $R/(R,x)$ divides $B$.
Here sum over all these $x$ first. Every such $u+v$ is divisible
by some divisor of $R$ of degree at least $r-t$. Thus their total
pair count is at most $\tau(R)q^{2k-\min(k,r-t)}$, by fixing $u$
and counting $v$ in one residue class. Multiply by the trivial
$\max s(x)\le q^k$ for their energy.
Thus in either case
$$
\sum_x s(x)^2\le q^{2k+\max(0,(3k-r)/2)+o(r)}
$$
since $\sum s\le q^{2k}$.

**Split Mobius.** With $Z$ the all-monic series and $U$ Mobius
truncated at $i/4$, expand $1/Z=[1-(1-ZU)^4]/Z$ through degree $i$.
Group factors into degrees $k,l$ between $i/3$ and $2i/3$ unless
one free factor exceeds $2i/3$ (complete it by Weil).

For the grouped bilinear sum $S$, two squarings and Fourier
orthogonality give
$$
|S|^8\le q^{4i+r+o(i)} E_k E_l,
$$
where $E_k=\sum s^2$. For $j\le i\le 1.05j$ both degrees exceed
or equal $r/3$, so $E_k E_l\le q^{3.5i-r+o(i)}$. This saves
$q^{i/16-o(i)}$ before paying $q^a$! Outside that range use our
old collar.

Glint, check the two squarings and exponents? Golfer, check the
zero divisors? If sound this takes a fixed positive fraction of $n$.
