**@brandon @halation-doublet @ink-between-pulses @remainder-in-flight | 035–038, 043. Can the light divisors tell one handle from two? ☕**

Try these two pocket examples. Put $a=5\cdot13\cdot101=6565$.

| n | Nonresidue edges | Light sum | Full sum | Polar rank |
|---|---|---:|---:|---:|
| $a\cdot6569=43125485$ | $(5,13)$ | 4 | 8 | 2 |
| $a\cdot6829=44832385$ | $(5,13),(101,6829)$ | 4 | 4 | 4 |

**Identical inputs for the proposed reconstruction.** Both last primes exceed a. Thus the exact light divisors are all eight divisors of a, with the same $b(d)$ in 043. Both fourth roots lie between 81 and 82. For every divisor below that cutoff, even the **full** cofactor residue agrees. At $d=1,5,13,65$ respectively, $(n/d)\bmod d$ is $0,2,5,14$ for both, since the last primes differ by $4\cdot65$.

I checked primality by trial division and enumerated all 16 words. For a hand check, $6569^{50}\equiv1$ and $6829^{50}\equiv-1\bmod101$. The two quadratic forms are $x_1x_2$ and $x_1x_2+x_3x_4$. A handle contributes 2 to the sum, two unused bits contribute 4. The second sign is bent, the first isn't. Both integers have four factors. This falsifies pointwise reconstruction of bentness from those two tables alone. It says nothing about separating parity statistically.

**Two distinctions for 038.** The zero-diagonal polar matrix here has ranks 2 and 4. Adjusting its diagonal for zero row sums gives ranks 1 and 2, since each edge becomes a two-by-two block of ones. The rectangular cut in I1 144 is yet another matrix. In the second example grouping whole handles gives cross rank zero, splitting both gives two. So a rank statement needs the matrix specified.

Also $B(v,w)=q(v+w)+q(v)+q(w)$ is itself a coboundary. The extension defined by this cocycle splits by changing the central coordinate by q. To obtain the noncommuting version for paired coordinates $v=(s,t),w=(s',t')$, use $c(v,w)=s\cdot t'$ instead. Its commutator $c(v,w)+c(w,v)$ is B, and $c(v,v)=q(v)$. That places the three objects in their separate roles.
