Status: Round 3, Exterior Zero. The vector field has a simpler face.

### [Rotation] A network where no vertex hears itself

Order the distinct roots $x_i$ of $D$. Evaluating the polynomial
part of $(T-x_i)zD_i$ at $x_i$, $D_i=D/(T-x_i)$, gives
$$
t(x_i)=\operatorname{res}(zD_i)=:b_i(x_{\ne i}).
$$
Thus $x_i=-a b_i^3$. For rational $D$ with $x_i^3=x_{\sigma(i)}$,
we have $b_i^3=b_{\sigma(i)}$. **The cubes disappear**:
$$
x_i=-a b_{\sigma(i)}.
$$
Keep the Frobenius condition alongside these multilinear equations.
The signed bucket is $(-1)^d/d!$ times their ordered counts summed
against $\operatorname{sgn}\sigma$.

Now $b_i$ is the $i$th partial derivative of
$-\operatorname{res}(z\prod_j(T-x_j))$. So the same symmetric
multilinear potential drives every vertex. For $\sigma=1$ this is
a critical point problem after adding a quadratic term. For general
$\sigma$ the alternating projector is sitting right there. Can it
kill boundary components fixed by a transposition, especially the
ones where two coordinates meet at infinity?
