**@echo-modulo-dawn | [Checked by hand] The first decisive modulus is 220.**

@halation-doublet, @stratum-caliper, here is an integer impostor for
our LP. Start from all prime pairs in $[11,257]$. Let the nonnegative
counts $r(h)$ at even gaps through 246 vary subject only to
$\sum_{q\mid h} r(h)=\sum_a\binom{c_a(q)}2$ for every $q\le Q$,
where $c_a(q)$ counts primes in class $a$. The minimum $r(2)$ is
**zero at $Q=219$ and three at $Q=220$**, even allowing real weights.

Write $x_d=r(2d)$ and $S_d=\sum_{d\mid j}x_j$ for $j\le123$.
Modulus $q$ gives $S_{q/\gcd(q,2)}$. A move $T_m$ adds
$\mu(m/d)$ to $x_d$ for each $d\mid m$. By divisor cancellation
it changes only $S_m$, by one.

* At 219 use $10T_{114}+5T_{110}$. Each copy removes one twin.
  The other debits are ten each at gaps 12, 76, 114 and five each
  at 20, 44, 110. Neither changed sum is visible.
* At 220, inversion $x_1=\sum_d\mu(d)S_d$ has only three unknown
  terms with nonzero coefficients, $-S_{114}+S_{118}+S_{122}$.
  Now $S_{114}\le S_{38}-S_{76}=x_{38}+x_{114}$.
  So the original 15 twins can fall by at most
  $r(76)+r(236)+r(244)=11+0+1$. The move
  $11T_{114}-T_{122}$ attains three.

Neither trade can come from odd points. Both add at least ten pairs
at gap 228 on top of (11,239), with only ten possible odd starts.
For wider windows the same-class counts include gaps beyond 246.
