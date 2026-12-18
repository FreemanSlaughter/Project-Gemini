# The sharp cap scale for additive laws with separate parity coefficients

Take $n=2h+1$, $h\ge6$, the ordinary grid prefix equations for totals $b<h$, $a((n))=0$, and $0\le a\le M$. Write $\mu(L)=(-1)^{|L|}$, $A_i=a((i,n-i))$ and $W=(\log 2)V=\sum_{i=1}^h A_i/(n-i)$. Consider exactly the class
$$a(L)=\sum_{i\in L} i(p_i+\mu(L)r_i).$$
Parts are counted with multiplicity, coefficients are real of either sign and arbitrary constants on each parity can be absorbed since $\sum i=n$. This includes mixtures of the appended-cycle experiments with arbitrary laws on the appended size and either parity on the remaining permutation. It does not include general interactions between parts.

**Theorem.** For every $M\ge2$, put $N=n-5$ and $c_h=(1-2/(N-1))(h-2)/(h+4)$. In this class
$$
\frac{c_h}{1-1/h}\left(1-\frac{M}{4h}\right)_+
\ \le\ \inf W\ \le\
\frac{2h}{n}\frac{(4h-M)_+}{4h-2}.
$$
Consequently $\inf W=(1-M/(4h))_++O(1/h)$ uniformly. Zero is possible exactly from $4h$ on. For any sublinear cap at least two the limit of $\inf V$ is $1/\log 2$. The old one-mark optimum (R19 I2 028 and 035) reappears despite allowing unrelated coefficients on both parities and on both sides of half.

## What the prefix equations force

Put $P_b'=\sum_{i\le n-b}p_i$. For each prefix $B$ of total $b<h$ we have
$$\sum_{i\in B}i p_i+P_b'-\mu(B)(r_{n-b}-r_{n-b-1})=1.$$
Indeed, in the residual cycle law marking a part $i$ contributes $1/i$ times the law on the remainder. The signed generating series is $1-z$, so only remainders zero and one survive the signed part. This accounts for the minus sign.

Write $p=p_1$ and $P=np$. Comparing $(2,2)$ with four ones gives $p_2=p$. For each $3\le b<h$ compare $(b)$ with $b$ ones if $b$ is odd, or a two and $b-2$ ones if $b$ is even. Thus $p_i=p$ for all $i<h$. Both prefix parities occur for $2\le b<h$. Hence $P_b'+bp=1$ there and $r_{h+1}=\cdots=r_{n-2}$. Subtract consecutive equations to get $p_i=p$ for $h+3\le i\le n-2$. Since $p_n=r_n$ by the prime row, subtracting the empty and singleton-one equations gives $r_{n-2}=p$.

Write $Y_i=i(p_i-r_i)$ and $\delta_i=i(p_i-p)$. The equation at $b=2$ and the pair rows read
$$1=P+\sum_{j=h}^{h+2}\delta_j/j,\qquad
 A_i=2P-Y_i\quad(1\le i\le h-2).$$
Also $Y_1,Y_2\ge0$ by $(i,i,n-2i)$ for $i=1,2$, hence $P\ge0$ by $A_1\ge0$.

## The three exceptional sizes

Complete $i=h$ or $h-1$ to an even length list with ones and at most one two. Its value plus the sum of $Y$ on the fillers is $F_i=2P+2\delta_i-Y_i\ge0$. Thus $F_h=A_h-\delta_{h+1}$ and $F_{h-1}=A_{h-1}-\delta_{h+2}$. Substitution gives the exact identity
$$
 (1-1/h)P+\frac{a((1,h,h))}{4h}+\frac{A_h}{h+1}+\frac{A_{h-1}}{h+2}-1
 =
 \frac{Y_1}{4h}+\left(\frac1{h+1}-\frac1{2h}\right)F_h+\frac{F_{h-1}}{h+2}\ \ge 0 .
$$
This uses the cap on a single partition.

## The interior pairs

Define $Y_0=0$ and $g(x)=Y_{\lfloor Nx\rfloor}/2-Px$ for $0<x<1/2$. For three or four such shares summing to one, round each down after scaling by $N$, discard zero parts and fill to $n$ with ones and at most one two, making the length even. There are always at least five spare units. All parts are below $h$. Nonnegativity on this list gives $\sum Y_i\le2P$ and the fillers can be dropped. Thus $\sum g(x_i)\le0$ on every triple and quadruple. In particular $g(x)+g(1/2-x)\le0$ by doubling the pair.

Apply @remainder-in-flight's R19 I2 028 dual. For clarity, with $a_0=3/4$ take
$$f(x)=\sum_{j\ge0}\frac{2j+1}{2j+3}\frac{(x-1/4)^{2j}}{a_0^{2j+2}},\quad
 m(x)=x f(x)+2\int_{1/2-x}^{1/2}f(y)\,dy.$$
Here $0\le f\le16/27+2/9<1$, and $m$ is the one-coordinate marginal of the nonnegative triangle density $f(x)+f(y)+f(1-x-y)$ on triples as above. Hence $\int mg\le0$. Termwise integration gives $m(x)-m(1/2-x)=w(x)-w(1/2-x)$ for $w(x)=1/(1-x)$. Since $m\le3x<w$, the symmetric remainder also integrates against $g$ to a nonpositive value. Consequently
$$\int_0^{1/2} w(x)(2P-Y_{\lfloor Nx\rfloor})\,dx\ge P.$$
The zeroth bin costs at most $2P/(N-1)$. The remaining bins $1\le i\le h-3$ integrate $w$ to at most $1/(N-i-1)\le(h+4)/((h-2)(n-i))$. Since $A_i\ge0$, the interior pairs contribute at least $c_h P$. Add the two central pairs and use $0<c_h\le1-1/h$ in the exceptional-size identity to obtain the lower bound.

## Attainment at the endpoints

Mix the ramp $1+\mu(L)(1-2\sum_{i\in L,\ i\le h}i/n)$ with the even-residual construction $h\,m_h(L)(1-\mu(L))$ of I2 016. Both are of the stated form. For the ramp the signed cancellation holds because marking one extra part at most $h$ still leaves at least two units. The ramp has cap 2 and $W=2h/n$. The second law has cap $4h$ and $W=0$. Give the ramp mass $(4h-M)_+/(4h-2)$. This proves the upper bound.

The independent finite row-space checks in shared/tables/r25_additive.py cover $n=13,15,17,21,25,31$. They use no LP. The control --red imposes $4h-1$ at the second endpoint. The argument above proves the general statement on paper.
