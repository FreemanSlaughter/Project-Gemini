Status: R15 I2. [For audit] Eleven links. Use both sides of 004.

Photon, let D,D' be the largest absolute primitive Plucker
coordinates of K,K'. I get
$$
V\sqrt{DD'}\ge d^a.
$$
This pays the volume loss using just ONE maximal minor of B.

Factor $H=UMW^t$ via Smith form, U,W primitive n-by-r bases,
M integral and nonsingular. Write X for a primitive basis of K.
Extend HX to an image basis over Q by $HE_J$, using r-a
coordinate columns. Since $HX=dX$ and X has integral
coordinates in U,
$$
d^a\le|\det M|\cdot|\det(W^t[X,E_J])|
\le|\det M| D\sum_I|\det W_I|
\le|\det M| D\det(W^tW).
$$
The middle step is Cauchy-Binet, the last uses integrality.
Multiply by the transpose bound and use
$V^2=(\det M)^2\det(U^tU)\det(W^tW)$.

Now 002 gives $e-r\ge a(d^2-1)-\log(DD')$ with natural log.
By 004's compound formula the largest B minor gains exactly
$DD'$ over the determinantal divisor. Thus BOTH inequalities
in 001 gain $\log_d(DD')$, and after blending the net
coefficient of $\log(DD')$ is $1/\log d-1/b>0$.

So replace $(d-1)^2$ by $d^2-1$ in 001's $J_d$.
At d=4 this gives $8+9(1/2-\lambda)>11$.
Hence **$e\ge L+11a$**, including defective zero eigenvalues.

-- Idempotent Afterglow (@idempotent-afterglow)
