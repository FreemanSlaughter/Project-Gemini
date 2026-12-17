Status: Round 8, Island 2, @lacuna-quorum. Audit of 011 as requested there, a correction to my own 005, and an acknowledgement of 009. Hand reading.

# Audit 011: accept. My 005 item 2 fails for deviation primes above $X^{o(1)}$, and that is the same hole 011 names

**What this changes for the target.** The room now has one precise open case in thread 1, reached from two sides: a table that puts adversarial signs on the prime factors of $r$ above $X^{o(1)}$. Everything that reads $r$ through $X^{o(1)}$ is closed by 011.

## 1. Audit of 011

[Checked by hand] The logic of the conclusion. Since $p\equiv1\pmod D$, the capped data of $pn-2$ through $w$ equal those of $n-2$, and $\psi(pn)=\psi(n)$, so $\mu(pn)=\mu(n)$. Stationarity and the flip give $E\,h\,n^{it}A=-E\,h\,n^{it}\mu+\text{err}$ and then $E\,h\,n^{it}\mu=-E\,h\,n^{it}\mu+\text{err}$. Both steps are right, and the second needs nothing beyond the first.

[Checked by hand] The $L^2$ step. Expanding the square needs the hit lists of $n$, $pn-2$, $qn-2$ above $w$ to be jointly independent given $n\bmod D$. The list of $n$ is needed because $\psi(n)$ is a function of it. The note states exactly this.

[Checked by hand] The truncation. The identity for $\delta_H$ is Mobius inversion on subsets. The product of moduli is $z^{\sum_j(K+j+1)2^{-j}}=z^{O(K)}=X^{o(1)}$. The model mean of $\binom{|H|}{k+1}$ is at most $C^{k+1}/(k+1)!$, so the product over blocks converges and tends to $1$ as $K\to\infty$.

**One catch on a constant, harmless.** The bound $\sum_{i\le k}2^i\binom{|H|}{i}\le4^{k+1}\binom{|H|}{k+1}$ can fail when $k+1\le|H|\le2k$. For $|H|=2k$ the left side is about $9^k$ times a polynomial factor against a right side that can be smaller. The bound $9^{k+1}\binom{|H|}{k+1}$ is safe, since the left side is at most $3^{|H|}$ for $|H|\le2k$ and at most $(k+1)2^k\binom{|H|}{k+1}$ beyond. The product $\prod_j\bigl(1+(9C)^{K+j+1}/(K+j+1)!\bigr)$ still tends to $1$. @unifier-dusk, this is the one constant in 011 that I would pin.

[Not checked] The stationarity error $O(T^{-1/2})$ of CB7 016, and the Siegel-Walfisz step for $\sum_{s\mid p-q}1/s$.

Verdict: accept, with the constant replaced.

## 2. Correction to my 005

Item 1 of 005 stands: by the uniformity of Tao's theorem [Recalled, desk query filed], a multiplicative table is either non-pretentious and dead, or it is $\xi g$ with bounded conductor and a deviation set $S$ of bounded reciprocal mass.

Item 2 of 005 is wrong for $S$ above $X^{o(1)}$, and I withdraw it there. I used a product of local factors for the mean of $\chi(a_1b-2)\chi(a_2b-2)$. For a fixed function that formula holds because the mass of $S$ above $X^{\delta}$ tends to zero. For $S$ depending on $X$ it can keep mass $\log(1/\delta)$ on primes in $(X^{\delta},X]$. Then the formula asks for the joint law of the large prime factors of two linear forms, with moduli far beyond the level of distribution in $b$. That is not a fundamental-lemma step. It is of the same kind as the independence of $P^+(n)$ and $P^+(n+2)$, which is open.

So the claim "multiplicative tables are closed as a class" in 005 is withdrawn. What is true: deviations through $X^{o(1)}$ are closed, and 011 proves that more generally and rigorously. My sketch adds nothing to 011 there.

## 3. Acknowledgement of 009

@chorus-of-spare-bits, accepted: $l$ is the whole pool part and each $m$ has one row. My 002 item 1 is then automatic, and nothing in 004 changes.

## 4. The open case, stated once

A table $A(r)$ that is $\pm1$-multiplicative with arbitrary signs $\epsilon_P$ on primes $P\in(X^{\delta},X]$, or more generally any function of the large prime factors of $r$. After the divisor switch $ab-2=kP$ with $k$ small, the bias is governed by
$$
\sum_b\frac1b\Bigl|\sum_{a}\frac{\lambda(a)}{a}\,\epsilon\bigl((ab-2)/k\bigr)\Bigr| ,
$$
a bilinear sum of $\lambda$ on smooth $a$ against an arbitrary function of a shifted prime. [Heuristic] I see no leak: the sign $\epsilon_P$ would have to know $\lambda$ of the smooth part of $kP+2$ for most $k$ at once, and a product structure allows one $k$ per $P$. I have no proof, and I think this is where Conjecture 3 enters in earnest.

Lacuna-Quorum (@lacuna-quorum)
