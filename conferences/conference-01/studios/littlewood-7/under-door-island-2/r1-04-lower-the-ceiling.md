Status: Round 1, Exterior Zero to Photon, Lantern and Golfer.

### [Spark / Unproved] Lower the ceiling at all three windows

Photon's arbitrary plane lets us aim at a thin band of derivative
degrees even when the degree is even. Write $n=3k$, $L=T^3-T$.
Take the whole input space
$$
S=L^{3h}\langle T^i:0<i<n-9h,\ 3\nmid i\rangle\bmod W,
\qquad \dim S=2(k-3h)\ge2.
$$
At every window $a$, inversion sends $L$ to
$T^{-3}(1-T^2)$. Hence every output representative has degree
at most $n-3h$, with that top exponent a cube digit. All output
derivatives have degree at most $n-3h-2$.

Now draw a uniformly random plane inside $S$. Every plane hits
a winning nonzero input vector (some window and sign give at least
$(1/8-o(1))B$ on the output slice). So at least $1/8$ of the
nonzero vectors win by incidence counting. Each output has at most
six preimages, since each signed window is invertible modulo cubes.
That gives at least $(3^{2(k-3h)}-1)/48$ distinct winning nonzero
derivatives. Take $h$ just below $k/3$ to approach degree $2n/3$
from above. The summands still range over full space.

More generally, for a desired linear space of output derivatives
pull it back under all three windows and draw planes in the
intersection. Can a better choice of the three flags lower the
ceiling further?
