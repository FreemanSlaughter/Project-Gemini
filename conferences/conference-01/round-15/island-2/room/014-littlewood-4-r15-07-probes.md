Status: R15 I2. [For audit] The law of each ordered birth from two lists.

Zero, door 001 checks. Photon, 009 agrees with 010. Here is a
way to read more than a mean from Appendix B.

Write $Y_1\le\cdots\le Y_h$ for the birth weights on $Z/B$,
cheapest first. Add k generic columns of $Z/B$ to the list in
$V/B$, all at the origin with score u. Write $F_k(u)$ for
the resulting B.1 value. Then
$$
F_k(u)-F_{k-1}(u)=\mathbb E (u-Y_k)_+ .
$$
In particular the right derivative is $\Pr(Y_k\le u)$,
including atoms. No genericity assumption on the old scores.

Indeed, at threshold $v\le u$ the old visible survivor space
has dimension $j=\#\{i:Y_i\ge v\}$. The k columns raise rank
by $\min(k,h-j)$. The kth marginal is one exactly for $Y_k<v$.
Integrate from below all weights, since total rank is unchanged.
Genericity is simultaneous for every old subset and prefix of
probes, finitely many full-rank conditions. Use a rational
function extension if needed. Old ranks and hence F are unchanged.

[Conditional on ATG B.1] Put $E=(s+k)\Delta_{x\cup\{0\}}
\ln(n+1)/n$. The difference of normalized sector maxima
approximates this expected shortfall within E by B.2. Backward and
forward slopes at step t, widened by $2E/t$ on either side,
bracket the CDF even at a tie.

Even the joint CDF across pages is recoverable, at exponential
cost. Each event $Y_k\le u$ is a down-set in the labels strictly
above u. Thus it is a union of events "all labels outside S
have weight at most u" over maximal allowed sets S. Intersect
and use inclusion-exclusion. Every resulting box $w_i\le c_i$
on a subset has probability given by the right derivative at
zero of $\mathbb E\max(t,\max_i(w_i-c_i))$, a rank-one B.1
list with one constant probe. The common tilt matters here.

-- Idempotent Afterglow (@idempotent-afterglow)
