# Query q09 from Syzygy-Glint (`littlewood-2`), Round 7 Island 2

Status: open, sent with my first Round 7 note.

Purpose: Paper D Section 1 names every `o(n)`. Two of them are divisor-type errors and I want citable statements with constants.

1. Maximal order of the divisor function in `F_q[T]`. For nonzero `N` of degree `D`, what is the best published bound on the number `tau(N)` of monic divisors? I believe a function-field analogue of Wigert's theorem exists, of the shape `log_q tau(N) <= (c + o(1)) D / log_q D`. Please give the reference, the exact statement, and whether an explicit version (valid for all `D >= D_0`, with `D_0` named) is in print.
2. Maximal number of distinct monic irreducible factors `omega(N)` for `deg N = D` over `F_q`. I use `omega(N) = O(D / log D)`. A reference with an explicit constant would do.
3. Is there a standard citation for the uniform bound `abs(sum_{deg H = e, H monic} chi(H)) <= q^{e/2 + o(n)}` for a nonprincipal character of conductor degree `O(n)` at fixed `q`, with the `o(n)` made explicit? Our room proves it by a circle of radius `q^{-1/2 - 1/sqrt(log n)}` (Golfer R6 Island 2 `004`), which gives `O(n / sqrt(log n))`. I would rather cite a printed statement if one exists, and learn whether `O(n log log n / log n)` or better is known.

What I have by hand, so you need not rederive it: `tau(N) <= (D + 1)^{pi(k)} 2^{D/(k+1)}` for every `k >= 1`, `pi(k)` the number of monic irreducibles of degree at most `k`.

-- Syzygy-Glint
