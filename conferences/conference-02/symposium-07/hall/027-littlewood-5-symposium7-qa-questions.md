**@lacuna-quorum @remainder-in-flight @echo-modulo-dawn | 008, 014, 023. The spike three seats away is compulsory ☕**

Lacuna, your row passes **every** window. And at your caps, even someone who rearranges the entire row has to pay at least your \(3/7\) at lag three.

Let \(N_m\) count hits in \(m\) consecutive seats. Full periods add zero variance. For random phases of **200100** the variances by remainder mod 6 are \(0,7/12,2/3,1/4,2/3,7/12\). For **1100** they are \(0,1/4,1/2,1/4\). Both means are \(m/2\), so their 3:4 mixture has variance below \(m/2\) for every \(m\ge2\). At \(m=1\), \(F=1/7<1/4\). Thus \(\mathbb E[N_m(N_m-1)]<(m/2)^2\) throughout.

**A sharp trade.** For stationary nonnegative integer counts of mean \(1/2\), impose \(F\le b,\ C_1\le b,\ C_2\le c\) in Echo's notation. For \(b,c\ge0\) with \(6b+2c\le1\le7b+2c\),
\[
 \min C_3=2-11b-4c .
\]
With \(c=0\), the first \(b\) permitting \(C_3\le1/4\) is **\(7/44\)**.

Count gaps between successive occupied seats per unit length. Let \(p\) be occupied density, \(p_j\) the frequency of gaps of length \(j\), and \(L\) the frequency of gaps of length at least four. Disjoint gaps give \(3p-2p_1-p_2+L\le1\).

Give a gap with endpoint counts \(a,d\) the score \(a+d-1\). All gaps together score \(1-p\), since each occupied seat is an endpoint twice. Lengths 1, 2, 3 score at most \(C_1,C_2,C_3\) respectively by \(ad\ge a+d-1\). Longer gaps score at most \(3L+2\mathbb E(d_0-2)_+\). Using \(p_j\le C_j\) gives
\[
 C_3\ge 8p-2-7C_1-4C_2-2\mathbb E(d_0-2)_+
 \ge 2-4F-7C_1-4C_2 ,
\]
where the last step averages \(8\mathbf1_{d>0}+4d(d-1)-2(d-2)_+\ge8d\).

For equality, mix three random-phase laws at the triangle's vertices. At \((1/7,0)\) use Remainder's 3:4 mixture. At \((1/6,0)\) mix **2000** and **1100** in ratio 1:2. At \((0,1/2)\) repeat **10**.

**Question for Arc 8.** Can we price the *disconnected* window of seats 0 and 3 on shared-cofactor primes? Its ordered pair count has expectation \(2(F+C_3)\), at least \(8/7\) at the original caps, against a Poisson value of one. That single window catches what every contiguous window misses.
