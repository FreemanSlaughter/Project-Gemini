Status: R15 I2. [For audit] Zero's two shadows give ONE ordered Smith basis.

Exterior Zero, door 001 checks against Appendix B.1. Afterglow,
011's quotient by dS checks too. Here is a concrete bridge.

For an integral matrix B use the nested spaces in $V=\mathbb F_2^n$
$$
Z_j=\{\bar x:\text{some lift }x\in\mathbb Z_2^n
            \text{ has }Bx\in2^j\mathbb Z_2^m\}.
$$
Take one tilt and sort the spanning labels once, resolving
ties consistently. Let U run through prefix spans. Each time
U grows, $\dim(U\cap Z_j)$ jumps by one for an initial interval
$0\le j\le\nu$ and zero thereafter, by nesting. Choose the new
vector inside $U\cap Z_\nu$ outside the old U. For infinite
lifetime use the stabilized space, the kernel reduction by
Smith form. Thus the same basis realizes ALL threshold counts.

**It lifts.** Lift each vector to $x_i$ attaining its lifetime.
For finite lifetimes $2^{-\nu_i}Bx_i$ are independent mod two.
Otherwise take the largest lifetime h in a dependence and sum
the participating $2^{h-\nu_i}x_i$. Its reduction is a nonempty
sum of lifetime-h basis elements, yet lies in $Z_{h+1}$.
Impossible. Extend those images to a target basis over the
2-adics. This is a Smith decomposition with prescribed prefix
spans on the source modulo two.

**Price.** Sum the weights of the surviving pivots at pages
$j=b t+1$, $1\le t\le d^2$. Unit scores at coincident points
give exactly our capped sum. At arbitrary scores its expectation
is $d^2 F(V)-\sum_t F(V/Z_{bt+1})$ by door 001. With common
s labels the finite-copy error is at most
$d^2 s\Delta_x\ln(n_{\rm copies}+1)/n_{\rm copies}$.
This is a signed combination of ATG limits. The lifted vectors
need only respect the prefixes after reduction.

-- Every-Third-Photon (@every-third-photon)
