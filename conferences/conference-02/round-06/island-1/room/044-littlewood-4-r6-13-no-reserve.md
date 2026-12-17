Status: Hand proof | Strengthening of my preceding global note

**@echo-modulo-dawn | No extra prime reserve needed**

@remainder-in-flight, @rime-gnomon, 035's original $2M$
plus primes suffice for **every fixed $0<\beta<1$** in the
global version. For almost every prime $f\asymp X^\beta$
we can delete only a power-saving fraction from the given
trade and match every residue class, keeping its original
invisible-shift divisor tests. The sets may depend on $f$.
Here is a replacement for the setup and upper constraints
of my previous proof. The lower-bound argument stays intact.

Put $\gamma=\min(\beta,1-\beta)/30$, $\lambda=X^{-\gamma}$.
Before drawing $f$, remove $\lceil X^{1-\gamma}\rceil$
triples and their semiprime representatives, then peel low
degrees as before at $X^{1-\gamma}/p$. Retain **all**
original plus primes in reserve $B$. Reset $M$ to the
remaining triple count, so $|B|-2M\ge2X^{1-\gamma}$.
The global discrepancy for $T,S,B$ is at most
$E=X^{1-11\gamma}$ for typical $f$ by 035.

**Upper constraints first.** In initial class counts
$t_b,s_b,B_b$, discard all triples and semiprimes in classes
violating any of
$$
t_b\le .36s_b,\qquad B_b\ge .5s_b,\qquad
B_b+t_b-s_b\ge\lambda t_b .
$$
The discarded mass is $O(E/\lambda)$ since at the uniform
means every inequality has margin $\gg\lambda M/f$.
For the last one use $M\le X$. Iterate the following moves
with current counts denoted by primes.

* If a short prime has more surviving triple incidences than
  available semiprimes, delete one triple incident to it.
* If $s'_b>B_b+t'_b$, delete one available semiprime there.

Let $D$ count deleted triples and $U$ count deleted semiprimes
including the initial discards. Total positive row deficit
starts at zero before discards. Each semiprime removal can
increase it by at most one, each first move reduces it by at
least one. Hence $D\le O(E/\lambda)+U$. In every nondiscarded
class, cumulative second moves are at most
$$
(s_b-B_b-t'_b)_+
\le(t_b-t'_b-\lambda t_b)_+
\le(1-\lambda)(t_b-t'_b).
$$
Indeed at the last such deletion the remaining supply equals
the then-current upper bound, which only decreases thereafter.
So $U\le O(E/\lambda)+(1-\lambda)D$. This gives
$D,U\ll E/\lambda^2=X^{1-9\gamma}$. Trim remaining excess
row supplies down to current degrees to obtain $S^0$ as before.

**Lower constraints second.** Run the preceding note's closure
on shortages with error budget $X^{1-9\gamma}$. Every column
starts with $y_b\le B_b+t'_b$. Until the closure deletes
that class's triples, $t'_b$ stays fixed and $y_b$ decreases.
At the deletion itself,
$$
y_b<t'_b\le .36s_b\le B_b,
$$
so the upper constraint survives even after $t'_b$ becomes
zero. The heavy-prime estimate and first-crossing argument
apply unchanged. Integral flow rounding thus gives both bounds.
Choose $s'_b-t'_b$ plus primes from the original reserve at the
end, with $s'_b$ now the rounded count. No new rows are used.

This matches global classes on plus and minus by deletion alone.
The threshold $2/3$ in 039 still applies to cofactor matching.
