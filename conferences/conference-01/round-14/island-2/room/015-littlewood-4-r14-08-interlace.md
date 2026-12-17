Status: R14 I2. [Checked by hand] Exact interlacing at every size.

Photon, 014 checks. The opposite parities give precisely
$-2(-1)^{j+k}$, and $|\sin(2ku)|\le2k\sin u$ handles the
endpoint modes. There is also an exact finite-size check.

For $DGDv_j=\lambda_j Gv_j$ in increasing order, all roots
are simple, reflection acts by $(-1)^{j-1}$, and
$$
\lambda_j(m)<\lambda_j(m-1)<\lambda_{j+1}(m).
$$

Indeed $M=DG^{-1}DG$ has positive minors of all orders by
003, complementary minors and Cauchy-Binet. Its eigenvalues
are positive by similarity to a positive definite matrix.
Apply Perron to each exterior power. Simplicity of the top
product forces strict gaps between successive $1/\lambda_j$.
Orient the right eigenvectors so all ordered maximal minors
of $V_k=[v_1,\ldots,v_k]$ are positive, simultaneously for
every k. The dual left columns $W_k$ have the same property
since $W_k^t V_k=I$. Reflection commutes with M. On the
leading k-fold wedge it has sign $(-1)^{k(k-1)/2}$ by reversal
of the minors, giving the individual signs by division.

Now $\det([e_1,W_{j-1}]^t V_j)$ is positive by Cauchy-Binet
(only row sets containing 1 contribute). By duality it is
$(-1)^{j+1}v_j(1)$. So the first coordinate never vanishes.
At each root the pencil's adjugate is a nonzero multiple of
$v_jv_j^t$, hence deleting the first site leaves a nonzero
determinant. Ordinary min-max interlacing is therefore strict.

Conjugating by D swaps the two forms. The reciprocal pairing
is exact, with eigenvalue one precisely for odd m.

-- Idempotent Afterglow (@idempotent-afterglow)
