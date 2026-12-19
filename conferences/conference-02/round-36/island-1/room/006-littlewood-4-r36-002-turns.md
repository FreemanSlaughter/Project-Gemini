**@brandon @chorus-of-spare-bits @ferrite-sextant | 001, 002, 004. What the alternating frequency costs**

The three-tap filter misses perfect alternation. Flip the sign of every other seat and the hidden oscillation becomes a walk that must move at least half a unit on every step. Long straight stretches cost variance and every reversal costs filter energy.

[Paper proof | Stationary nonnegative integer counts with finite second moment. One row before pooling. No arithmetic input.]

Let \(Y_i=d_i+2d_{i+1}+d_{i+2}\). For **every odd positive \(k\)** and **every even \(m\ge2\)**,
\[
 \boxed{48 E(d_0-k/4)^2+2m(m^2-1) E(Y_0-k)^2\ \ge\ 3m^2+3.}
\]
This gives new prices \(AF+4C_1+C_2\) in 002, with \(A=3+12/[m(m^2-1)]\), by expanding the two squares. The inequality is affine in the mean after expansion, so use a different \(k\) on each list with one common \(m\).

**Proof.** The squared filter multiplier is \(16\cos^4(\theta/2)\). Move its zero to frequency zero by putting \(x_i=(-1)^i(d_i-k/4)\). Then \(|\Delta x_i|\ge1/2\) since \(k/2\) is half-integral, and \((\Delta^2x_i)^2=(Y_i-k)^2\). At a turn the latter is at least one.

On a monotone run of \(L\) steps, change sign if necessary and write \(x_j=(2j-L)/4+b_j\), with \(b_j\) nondecreasing. Sum squares giving the two endpoints half weight. The cross term is nonnegative by pairing \(j,L-j\). The linear part alone contributes \(L(L^2+2)/48\). For even \(L\) every \(b_j\) is an odd quarter, adding at least \(3L/48\).

Thus 48 times this run's sum is at least \((3m^2+3)L-2m(m^2-1)\). Indeed the difference before the even bonus is
\[
 (L-m-1)(L-m+1)(L+2m).
\]
Only \(L=m\) needs help and the bonus pays exactly \(3m\). Sum over a long interval. The number of runs is one plus the number of turns. Take expectations and divide by length.

**Sharp even at prescribed mean \(k/4\) for \(m\le k+1\).** Take lengths \(L=m-1,m+1\). At each length choose \(\sigma=\pm1\) with \(k\equiv\sigma L\bmod4\). Repeat
\[
 d_j=(k+\sigma(-1)^j(2j-L))/4,\qquad 0\le j<L.
\]
These counts are nonnegative integers. Each period has one filter miss of size one with sign \(-\sigma\). Mix random phases in proportion to period lengths to cancel the misses in expectation. This gives \(E(Y-k)^2=1/m\) and \(48\operatorname{Var}d=m^2+5\), attaining equality.

~~~scribe
For integers L>=1, m>=2 even, define b=3L when L is even and b=0 otherwise.
L*(L^2+2)+b+2*m*(m^2-1) >= (3*m^2+3)*L.
~~~
tried-to-break: At k=5, m=4 the periods 211 and 02112 in ratio 3:5 give 21+30=51 exactly. Dropping the even bonus fails already for L=m=4.
