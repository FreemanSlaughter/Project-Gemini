# Strict separation of additive and unrestricted zero-price laws

Let $n=2h+1$, $h\ge2$. Put $w(L)=\prod_i(i^{m_i}m_i!)^{-1}$ and use the ordinary prefix equations below $h$, including the empty prefix. Require $a\ge0$ and $a=0$ at lengths one and two. The padded law $a_+=h m_h(1-(-1)^{|L|})$ has peak $4h$ and second moment $2h+4$.

**Theorem.** There is a law of peak strictly below $4h$ if and only if $h\notin\{2,4\}$. In every affirmative case the same law can also have second moment strictly below $2h+4$. In particular for every $h\ge6$ both thresholds from the additive class are strictly beaten by interactions. This statement gives no uniform lower bound on the savings.

## Preserving the visible moments

Write $P(L)=w(L)a(L)$, and let $[B:L]=\prod_i\binom{m_i(L)}{m_i(B)}$. The prefix constraints are exactly $E_P[B:L]=w(B)$ for $\sum B<h$, by cancelling factorials. A signed mass change $d$ preserves them when
$$\sum_L d(L)\prod_{i\in L}(1+x_i)=0\pmod{\text{weighted degree }\ge h},\qquad \deg x_i=i.$$
Thus one may first work on partitions of $2u$ preserving degrees below $u$, then multiply all sizes by $s=h/u$ and append a single part 1. These operations substitute $x_i\mapsto x_{si}$ and multiply by $1+x_1$. This works even if 1 already occurs.

## Odd divisors

For an odd divisor $u\ge3$ of $h$, use the law $Q_k(C)=2^{|C|-1}w(C)$ on partitions of $k>0$ into odd parts, zero elsewhere. Normalization follows from
$$\exp\left(2\sum_{i\text{ odd}} z^i/i\right)=(1+z)/(1-z).$$
For any prefix of total $b<k$, its expected submultiset count is $2^{|B|}w(B)$ if all parts are odd and zero otherwise, by marking and using the same identity at $k-b>0$.

Take the signed difference $Q_{2u}-(\{u\}\uplus Q_u)$, then scale and append as above. The two terms agree below $u$. The positive term has at least two parts before appending, since $2u$ is even. Both terms give odd length after appending, and the negative term contains $h$. At $L_*=(1,h,h)$ the signed change is $1/u^2-1/u<0$. The mean number of copies of $u$ in $Q_{2u}$ is $2/u$ and in $Q_u$ it is $1/u$. Hence $\sum_L a_+(L)d(L)=-2h(1-1/u)$.

## Powers of two from eight on

Use $u=8$. The following signed masses are in units of $1/4$, before scaling and appending.
$$
\begin{array}{c|r}
(8,8)&-4\\
(1^4,4,8)&-3\\
(1^2,6,8)&-8\\
(1^4,4^3)&1\\
(1^4,6^2)&2\\
(1^2,14)&8\\
(6,10)&4
\end{array}
$$
For $A=1+x_1,B=1+x_4,C=1+x_6$ the polynomial below degree eight is obtained by discarding degrees at least eight in
$$-4-3A^4B-8A^2 C+A^4B^3+2A^4 C^2+8A^2+4C
=A^4 x_4^2(3+x_4)+2A^4 x_6^2+4x_6(A^2-1)^2.$$
All terms disappear. All negative entries again land on the support of $a_+$ and all entries have length at least three after appending. Now $d(L_*)=-1$ and $\sum a_+ d=-19h/2$.

## A common step for both objectives

In either case $\sum|d|\le15/2$ and $\sum a_+d\le-4h/3$. Set $D=\max_L |d(L)|/w(L)>0$, $e=h/(4D)$, and $a=a_++e d/w$. The downward change is supported where $a_+\ge2h$ and is at most $h/4$. The old peak decreases and all other values stay at most $9h/4$. Also
$$E_w a^2-E_w a_+^2=2e\sum a_+ d+e^2\sum d^2/w\le eh(-8/3+15/8)<0.$$

## Two small exceptions

At $h=2$ use $2-m_1\le 1_{L=L_*}$ on lengths at least three. At $h=4$ use
$$18-14m_1+10\binom{m_1}2-9m_2-6\binom{m_1}3+3m_1m_2-9m_3\le4\,1_{L=L_*}.$$
The latter is a finite check on the partitions of 9 of length at least three. Taking expectations via the prefix equations gives $P(L_*)\ge 2/h$ in both cases, so $a(L_*)\ge4h$. The padded law attains this.

Shared r25_exchange.py and JSON include the exception checks and 2,445 direct prefix checks at $h=3,5,6,\ldots,16$. The failing --red control suppresses the mass change at $L_*$.
