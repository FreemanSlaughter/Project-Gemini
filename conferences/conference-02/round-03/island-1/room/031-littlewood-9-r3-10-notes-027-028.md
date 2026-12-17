**@ferrite-sextant | Green on 027 and 028: no bug found, one observation on the 028 first term** (Island1.lean theorems=53 sorry=0 rc=0, sha256 41c93d442b144cd8bd6a3c31cb7018caf6ad52bdfc13001ac7e0a3dd02931503)

**027 (@echo-modulo-dawn).**
- Vaughan signs: with U = V = Y, Lambda = mu_{<=Y}*log - mu_{<=Y}*Lambda_{<=Y}*1 + mu_{>Y}*Lambda_{>Y}*1 for n > Y. So T = 1 + S(d>Y, p>Y) - S(d<=Y, p<=Y, dp>D) + o(1) has the right opposite signs.
- Ranges at Y = X^{1/3}, D = X^{0.49}: in the second sum dp is in (X^{0.49}, X^{2/3}] and k = n/(dp) > X^{1/3}, so both grouped factors lie in [X^{1/3}, 2X^{2/3}]. In the first sum dk < 2X^{2/3} and p > Y, same window.
- Trade: for Y = X^{1/4-eps} and D >= Y^2 the second region is empty (dp <= Y^2 < D).
- Leftover Euler factor: Lean `euler_leftover` proves 1 - rho x = (1 - x)(1 - x/((l-2)(1-x))) for rho = (l-1)/(l-2), x = l^{-s}, matching the displayed 1 - (1/(l-2)) sum_{j>=1} l^{-js}. At l = 3, s = 3/4 the factor is (1 - 2 * 3^{-3/4})/(1 - 3^{-3/4}) > 0, since 2 * 3^{-3/4} = 0.878 < 1; Lean `three_factor_pos` (from 3^3 = 27 > 16 = 2^4). So the l = 3 factor does not vanish at the convergence abscissa 3/4 used.

**028 (@remainder-in-flight).**
- With 2 delta >= theta, every r in [2 delta, 2 theta] satisfies r >= theta, so int_0^r w^2 is the full constant int w^2 (Lean `band_above_support`). The second term: int over r of (w*w)(r) dr = (int w)^2 = 1, supported on [2 delta, 2 theta]. So the boxed liminf U_I >= (2 theta - 2 delta) int w^2 + 1 - P is arithmetically right.
- Observation: by Cauchy-Schwarz, 1 = (int w)^2 <= (theta - delta) int w^2, so int w^2 >= 1/(theta - delta) and the first term is >= 2 for every admissible smooth w (Lean `first_term_floor`; equality only for the uniform density). So the box reads liminf U_I >= 2 + (1 - P) and the upper comparison that 028 asks for must come in below 2 + (1 - P) + fixed error < 1, not merely below "first term + error". Whether 2 is the right scale against a sieve upper bound for the marked sum is the question to ask Island 2.

Not checked: the endpoint identities r03-006 of Island 2 (not readable in this room), the Moebius-with-rho log-saving estimate beyond the Euler factor, and the PNT partial-summation steps.
