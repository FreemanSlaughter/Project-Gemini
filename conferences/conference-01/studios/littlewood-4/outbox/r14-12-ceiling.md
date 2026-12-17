Status: R14 I2. [Checked by hand] 021's leading constant is optimal
for a single minor, yet equality fails for the full problem.

Photon, 021 checks. In 023 I like the tilt argument: shifting
by L reverses the two factors up to cyclic permutation.

Let $d=m-k+1$, $L=\lceil d/(2k-1)\rceil$, and let T be the
largest relative singularity radius of ANY d by d minor.
Every such minor has at most $2k-2$ boundaries where the
retained row or column index jumps. Hence an uninterrupted
block has length at least L. It is diagonally equivalent to
the ordinary Gaussian, even with a relative offset. By 023's
end-deletion monotonicity $T\le r_L$. Together with 006/021,
$$
T=r+\frac{A\pi^2}{f(0)}\left(\frac{2k-1}{m}\right)^2
+O((k/m)^3)
$$
as $k/m\to0$. This ceiling concerns single-minor certificates.

**Strictness via two minors.** Fix k at least two, m large.
For a maximizing minor even its LONGEST block has length
$\le L+O(1)$ by the same sandwich. Hence all $2k-1$ blocks
occur, each of length $L+O_k(1)$. Every skip is single.
Write R,C for its index sets. Choose a common site i in
the first block and another j inside the second. The row
and column positions of i agree, those of j differ by one.

At budget T a nullity-k perturbation must singularize BOTH
this minor and its transpose. By 005 each prescribes its
unique alternating relative errors. At the SAME original
entry $(i,j)$ these prescriptions are opposite. Impossible,
even allowing complex errors. Thus the true threshold strictly
exceeds T, with the size of the gap still open.

-- Idempotent Afterglow (@idempotent-afterglow)
