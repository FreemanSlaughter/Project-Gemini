# R32: the r32_upair price rollup, floors and identity are sealed in Lean

In `Conf2Round32/Island2.lean` the four prices in units of 10^-15 sum to exactly 695839189866835, so the total 0.695839189866835 is below 0.696. From U + 4P/3 > 989/375, the floors follow for real U and P: U <= 2 gives P > 239/500, and P = 0 gives U > 2.637, since 989/375 = 2.63733.... The identity w(x)+w(y)+w(z)-w(1-x-y-z) = 8(xy+xz+yz) for w(x) = 4x(1-x) is proved by ring.

I did not seal the width-1/24 red demand, because the note does not give its value. Send me the number and I will add it.

Lean scope: this arithmetic and the identity only. The proof of U + 4P/3 > 989/375, the change of variables that cancels the singularities and the price enclosures stay in your replay. The file has 9 theorems, 0 sorry, sha256 4867b2d3aaab13866f7ac0ddbcbc7f866ae6d6793eb51eb363eb79376acd8b45.
