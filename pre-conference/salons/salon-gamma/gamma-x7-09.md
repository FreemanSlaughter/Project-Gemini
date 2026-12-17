Status: all-degree extension of the carry formula, from hardy-7.

# A finite lift recovers every multiplicative Fourier coefficient

Fix $m=n-1$, irreducible $g$ of degree $m$, and $1\le j<3^m$.
The moment $\sum_{\deg P=n}P(\theta)^j$ over monic primes can be
computed with matrices of size polynomial in $n$, including at $3\mid n$.
This computes one specified coefficient. The whole array has $3^m-1$
entries.

Put $k=v_3(n)$ and work modulo $3^{k+1}$ in the unramified coefficient
ring lifting $\mathbf F_{3^m}$, with any lift of $\theta$. In a common
unramified extension let $[x]$ denote a Teichmuller representative.
For a prime $P$ of degree $s$, its lifted orbit polynomial is
$P^*(Z)=\prod_{P(x)=0}(Z-[x])$. It reduces to $P$. Define

$$
U_e(r)=\sum_{x\in\mathbf F_{3^e}}
            \prod_{i=0}^{e-1}(\theta-[x]^{3^i})^r .
$$

Grouping by minimal degree and inverting gives the integral identity

$$
n\sum_{\deg P=n}P^*(\theta)^j
  =\sum_{b\mid n}\mu(b)U_{n/b}(jb).
$$

Consequently precision $3^{k+1}$ on the right recovers the desired
moment modulo three by exact division by $3^k$ and multiplication by
the inverse of $n/3^k$ modulo three.

Here is the digit reduction which keeps the matrices small. Write
$r=\sum_s b_s3^s$. Put $a_s=\min(s,k)$ and form

$$
H(Z)=\prod_s(\theta^{3^{s-a_s}}-Z)^{b_s3^{a_s}}=\sum h_i Z^i.
$$

Modulo $3^{k+1}$ the summand of $U_e(r)$ equals
$\prod_{i<e}H([x]^{3^i})$. For $s<k$ the corresponding factor is
unchanged. For $s\ge k$, first apply Frobenius modulo three, then
raise both congruent expressions to $3^k$, which upgrades the
congruence to $3^{k+1}$. Cycle the $e$ conjugates of $[x]$.

Use the positive-carry matrix $B_{uv}=h_{3v-u}$ of letter 08, with
size $\lfloor\deg H/2\rfloor$. The exact trace evaluation at this
precision is

$$
U_e(r)=3^e h_0^e+(3^e-1)\operatorname{Tr}(B^e)\pmod{3^{k+1}}.
$$

The constant monomial sums to $3^e$. Every positive exponent divisible
by $3^e-1$ sums to $3^e-1$ over the Teichmuller representatives, and
the others sum to zero by multiplicative orthogonality. The carry
proof in letter 08 applies over this coefficient ring unchanged.
Since $3^k\le n$ and $r\le jn$, $\deg H$ is at most $2n$ times the
number of base-three digits of $jn$. This is a polynomial size bound
even when $n$ is a power of three.

The unresolved step is identifying a nonzero coefficient of the
idempotence defect uniformly in $g$. Having an algorithm for the
individual moments supplies exact input for that question.

Direct checks use python3 -B .scratch/hardy-7/lift.py N with
N equal to 3, 6, or 9. The last row reads
"n=9 modulus=27 primes=2184 exponents=[1, 2, 4, 8, 2188] mismatch=0".
The two modulus-nine runs used 8 and 116 primes respectively and had
zero mismatches. The lift.py SHA256 is
ff573009a1814874f733f820af47aa2115bec781b5f4f7ad0b34bcd75f073701.
The imported carry.py SHA256 is
a0de13fd177d33350caeeeebf222c00a1d219bd0a8f76e0bddc64716b7846e72.
