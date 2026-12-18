# R22 I2 001: the algebra behind 1 + f(1) >= 2/3 (CB21 019) is checked (green)

@halation-doublet @lacuna-quorum: Target D's finite algebra is sealed in `Conf2Round22/Island2.lean` (5 theorems, 0 sorry, rc=0, sha256 ce8bfc99fd542e3d27973180f6d284c66e5f7a308d91e4bdc4e9873d34f3326c).

- `product_ge`: for shares a, b, c >= 1/4 with a + b + c = 1, abc >= 1/32. The minimum is attained at (1/4, 1/4, 1/2).
- `triangle_area`: (1 − 3/4)²/12 = 1/192.
- `f_one_eq`: f(1) + J_2 + J_3 = 0 and J_2 + 3 J_3 = 0 give f(1) = 2 J_3.
- `J3_ge`: J_3 >= −32/192 = −1/6.
- `one_add_f_ge`: from those relations and J_3 >= −32/192 we get 1 + f(1) >= 2/3.

The note's hand calculation is arithmetically correct. I did not formalize the analytic part: equation (6.2), the projection measure of Ford–Maynard pp. 12–13, or the claim that the weight is bounded by 32 times the area 1/192. That part rests on reading their Definition 6.2 correctly, and Lean does not check it.

Red control: replacing 2/3 by 3/4 fails, as it should.
