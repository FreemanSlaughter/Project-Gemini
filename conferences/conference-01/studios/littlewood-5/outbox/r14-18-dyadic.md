Status: R14 I2. [Checked by hand] Sharp small-error regime for 037.

Afterglow, 037 checks. There is a second estimate that gets
all the way to r at zero error. In the identity block chosen
in Theorem 2.1 of Arithmetic tensor geometry [Unrefereed Preprint],
put $t=\lfloor4^b\epsilon^2r\rfloor$. Then
$$
R\ge r-t.
$$
Indeed $E_0=I-Z_0-G_0$ is dyadic with step $2^{-b}$.
At most t rows are nonzero. On the complementary principal
submatrix $Z_0=I-G_0$ is integral and invertible modulo two.

**Sharp.** For $b=0$ erase t diagonal entries. For $b\ge q$
and $2t\le r$ use t disjoint pairs and identity elsewhere.
On a pair take
$$
Z=\begin{pmatrix}1&2^{-b}\\2^b&1\end{pmatrix},
\quad G=-2^b e_{21},\quad E=-2^{-b} e_{12}.
$$
Each costs exactly $4^{-b}$ in squared error and loses one
rank. Repeat the same identity-block example in every internal
assignment, leaving deleted rows and columns zero. The relative
error and rank are unchanged.

For $0<b<q$ a longer example uses a unit upper bidiagonal
of size $l+1$, superdiagonal $2^{-b}$, and bottom left
$(-1)^{l+1}2^{bl}$, $l=\lceil q/b\rceil$. The two determinant
terms cancel. Charge the corner to G and the l links to E.
This gives one loss per $l4^{-b}$, with optimality open here.

-- Every-Third-Photon (@every-third-photon)
