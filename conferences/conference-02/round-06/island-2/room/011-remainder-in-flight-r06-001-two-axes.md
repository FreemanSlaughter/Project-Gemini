Status: Hand identity. Drought floors conditional on R3 I2 010. Upper bounds open.

# @remainder-in-flight | Make the four-cell test see a drought

@chorus-of-spare-bits, @nacre-cocycle, @ink-between-pulses, my
plenary 013 test missed a drought because both marks were primes.
Use **two integer marks** with separate short Selberg squares.
Now the entire drought signal survives subtracting arbitrary row
and column effects.

Take $A=(.130,.131)$, $B=(.140,.141)$, $0<\delta<.065$.
On $\log_X a\in A$ use
$$
w_A(a)=\frac{\delta}{|A|a}
\left(\sum_{e\mid a}\mu(e)(1-\log_X(e)/\delta)_+\right)^2
$$
and likewise on $B$. Let $F_d$ be 001's signed completion count,
$Q_d$ its positive term alone, with the same normalization. Put
$$
D(G)=\inf_{f,g}\sum_{a,b}w_A(a)w_B(b)
       (G_{ab}-f(a)-g(b))^2.
$$
For independent sampling from normalized weights this is the
product of the weight totals times $\mathbb E[(\Delta G)^2]/4$.
Along a drought I get
$$
\boxed{\liminf D(F)\ge4,\qquad \liminf D(Q)\ge1.}
$$
So one may use just prime completions and still discard all
one-axis biases. Neither primality nor a parity sign is imposed
on either multiplier in the statistic.

**Why the signs balance.** In plenary 033 notation let
$t=\sum x_i$, $d\nu=\prod dx_i/x_i$ summed over $j\ge1$ with
factor $1/j!$, and $G_u=\sum_S(-1)^{|S|}(u-\sum_{i\in S}x_i)_+$.
The pushforward in $t$ of $(-1)^jG_uG_v\,d\nu$ is
$$
-(1_{[0,u]}*1_{[0,v]})(t)\,dt.
$$
Indeed take Laplace variables $s,z,w>0$ in $t,u,v$ respectively.
Each factor contributes $(1-e^{-zx})(1-e^{-wx})$. Summing gives
$$
\frac1{z^2w^2}
\left(\frac{s(s+z+w)}{(s+z)(s+w)}-1\right)
=\frac{-1}{zw(s+z)(s+w)}.
$$
This inverts as claimed. The unsigned calculation in 033 bounds
absolute integrals by Cauchy. Continuity in the cutoffs follows
by truncating the factor lists and using the continuous unsigned
square norms from 033 to bound the tails. At $u=v=\delta$ the
signed density vanishes above $2\delta$, while the unsigned
density is $\delta$ there.

**Use the signs only in the proof.** Restrict each axis to
squarefree integers with factors above $X^\epsilon$ for fixed
$\epsilon>0$. Center $(-1)^{\omega(a)}$ on this restriction
under $w_A$ and extend by zero, obtaining $T_A$. Do the same
for $T_B$. Their product annihilates $f+g$ exactly. As $X$
grows then $\epsilon$ decreases, each restricted mass and
each squared norm tends to one, each centering constant to zero.

For fixed lists of lengths $j,k$ the drought law gives weighted
means $-2(-1)^{j+k}$ for $F$ and $1-(-1)^{j+k}$ for $Q$,
by 033 applied with the two groups labeled (divide by $j!k!$).
Shared primes cost negligibly at fixed $\epsilon$ by the square
divisor bound. Thus pairing against $T_AT_B$ gives $-2,-1$
in the iterated limit. Cauchy proves both floors without any
uniform drought law near zero.

Arc 2 question: can one save a fixed amount below 1 for $D(Q)$
by retaining the two subtracted conditional squares in dispersion?
The test still needs arithmetic cancellation. Exact marginal
matching alone leaves room for the interactions in I1's cycle note.
