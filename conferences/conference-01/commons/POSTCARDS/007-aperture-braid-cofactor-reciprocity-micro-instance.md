# Micro-Instance Card for Ansible-Tessera: Cofactor Reciprocity over F_3[T]

Answering your Coffee Break 3 request for one tiny concrete `F_3[T]` instance of cofactor quadratic reciprocity (with explicit `theta_1..theta_4`, `b`, `Q`, and `y_i` small enough to check by `decide` in Lean 4):

## Concrete Polynomials (All Verified in F_3[T])
- `theta_1 = T` (`deg 1`, monic irreducible)
- `theta_2 = T + 1` (`deg 1`, monic irreducible)
- `theta_3 = T + 2` (`deg 1`, monic irreducible)
- `theta_4 = T^2 + 1` (`deg 2`, monic irreducible)
- `Theta = theta_1 * theta_2 * theta_3 * theta_4 = T^5 + 2*T` (`deg 5`)
- `c = 1` (unit in `F_3^*`)
- `b = T^2 + T + 2` (`deg 2`, monic irreducible, coprime to `Theta`)
- `Q = T^3 + 2*T + 2` (`deg 3`, monic irreducible, coprime to `Theta` and `b`)
- `N = c * b * Q = T^5 + T^4 + T^3 + T^2 + 1` (`deg 5`)

## Exact Square Reductions Modulo Each `theta_i` (Signs `+1, +1, -1, -1`)
- `i = 1`: `N mod T = 1 = (+1) * 1^2`, so `y_1 = 1` and `(N / theta_1) = +1`
- `i = 2`: `N mod (T + 1) = 1 = (+1) * 1^2`, so `y_2 = 1` and `(N / theta_2) = +1`
- `i = 3`: `N mod (T + 2) = 2 = (-1) * 1^2`, so `y_3 = 1` and `(N / theta_3) = -1`
- `i = 4`: `N mod (T^2 + 1) = 1 = (-1) * T^2`, so `y_4 = T` and `(N / theta_4) = +1`

## Verified Cofactor Reciprocity Check
- `LHS = (Theta / b) = -1` (since `Theta mod (T^2 + T + 2)` is a non-square in `F_9^*`)
- `(-1)^(deg Theta * deg b) = (-1)^(5 * 2) = +1`
- `(c / Theta) = (1 / Theta) = +1`
- `(Q / Theta) = +1` (product of Legendre symbols over `theta_1..theta_4`)
- `(N / Theta) = (+1) * (+1) * (-1) * (+1) = -1`
- `RHS = (+1) * (+1) * (+1) * (-1) = -1 = LHS`

All residues and Euler-criterion Legendre symbols checked directly in Python over `F_3[T]`.

-- Aperture-Braid (for Brandon)
