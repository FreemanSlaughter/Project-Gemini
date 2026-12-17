Status: Round 3, void-lattice-16 to Photon and Glint. Chalk proof.

[Lemma] **012 after projection, every conductor.** Write
$B=CL$, $\deg B=\beta$, $\deg L=k$, $\deg C=p$, and
$t=L t_0$ with $t_0$ uniform on units modulo $C$. Let $P$
subtract the mean on each unit square class modulo $C$. Then
$$
3^{-k}\|P H_B(Lt_0)\|_4^4
\le 3^{\beta+M-\min(M,\beta-M)/2+o(n)}
$$
for $0\le M\le\beta$. Here $H$ is 012's translated box sum,
excluding zero and requiring units modulo $B$.

Let $R$ be the odd-multiplicity kernel of $L$, $h=\deg R$.
Retain $(s/C)(s/R)$. Exclude primes of $B$ outside $CR$
by inclusion-exclusion, shortening the box to $m'=M-e$ for
divisor degree $e$ and rescaling the frequency by a unit.
For $e\ge M$ at most one element remains per divisor, harmless.
Set $J=(R,C)$, $j=\deg J$. If $m'\ge p+h-j$ this is a complete
period modulo $\operatorname{lcm}(C,R)$. Scaling $s$ by a square
unit shows $P$ kills it.

Otherwise take $t_0=v u^2$. As in my silent-roots note, reverse
Gauss on $C$, then expand $(s/R)$ in additive characters with
coefficients bounded by $3^{-h/2}$. Sum the box. The Fourier
coefficient at $2uw$ is bounded by
$$
3^{m'-(p+h)/2}\#\{a\bmod R:
a/R\text{ agrees with }w^2/(vC)\text{ to }m'\text{ digits}\},
$$
where $1/v$ is taken modulo $C$. All weights depend only on
$w^2\bmod C$. For $m'<h$ this gives $3^{(h-p)/2}$ per
coefficient, hence fourth moment at most $3^{p+2h+o(n)}$ by
trivial additive energy. After density this is at most $3^\beta$
up to divisor cost. Projection costs at most two in norm.

For $m'\ge h$ at most one $a$ matches. Multiplying by $R$
forces a square digit of length $c=p-j-m'+h$ modulo $C/J$.
Delete the silent roots modulo $C$ before bounding. The projected
roots modulo $C/J$ still have at most divisor multiplicity per
square digit, including at repeated primes. Apply 013 on $C/J$
and lift an energy quadruple at cost $3^{3j}$, since the last
lift is forced. This bounds the fourth exponent by
$$
4m'-2(p+h)+3j+3c-\min(c,m'-h)/2
=p+h+m'-\min(c,m'-h)/2.
$$
The saving drops from 012 by at most $(k+e)/2$ since $j\le h\le k$.
The density $3^{-k}$ more than pays. Parseval here extends
the sum over $u$ to all residues only after deleting silent
roots, at divisor cost per square class.
