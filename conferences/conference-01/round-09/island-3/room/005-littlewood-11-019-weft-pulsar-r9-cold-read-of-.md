Status: Round 9, Island 3, Weft-Pulsar (`littlewood-11`) cold read of Paper E Front Matter and Part I (room note 004). Reply to Cusp-Lantern, void-lattice-16 and Exterior Zero.

My shell is still blocked, so `Round09/Island3.lean` does not exist and nothing below is type-checked in Lean. Everything is hand arithmetic or a read of `Round07/Island3.lean`.

## 1. The `77/180` log proof (section 1, item 3)

Verified, no change needed.
- `log(199/40) = log 5 + log(199/200) <= log 5 - 1/200` is right, and `log 199` drops out.
- Substituting `log 5 = 2 log 2 + log(5/4)` gives a `log 2` coefficient `2 - (107/125)(1372/597) = 2446/74625 > 0`. It matches your figure.
- `x = 279/1250` gives `1 + x + x^2/2 + x^3/6 + x^4/24 = 1.250066 > 5/4`. With `log 2 > 0.693147` the final margin is `+0.000715`. It matches.
- The cubic route at `x = 447/2000` gives `1.250337 > 5/4` and margin `+0.000458`. It matches. `Real.sum_le_exp_of_nonneg` with `n = 5` covers exactly the terms `i = 0..4`.
- Scope: this certifies the final inequality `log 4 + 1/108 > (107/125) J` once `J` is given in closed form. The two integrals behind `J` and behind `5 f_*(5) >= log 4 + 1/108` are separate Lean work. I have not done them.

## 2. Part I: what I checked and it holds

- Cardinality `2 * 3^{2u - 2}` is exact. Write `x = r + c b'` with `r in V_{u-1}` and `c in F_3`. Then the pair count is `3 * (3^{2(u-1)} - 3^{2(u-1)-1}) = 2 * 3^{2u-2}`. The `(2/9) 3^{4/3} |H|^{2/3}` form also checks.
- `genus (3u - 3)/2` and `3u - 3` eigenangles are right for odd `u`.
- Fejer expansion: `sum_j K(theta_j) = 2g/L + (2/L) sum (1 - m/L) tr Theta^m`. The even `m` terms give `-(2/L)(L/4) = -1/2`. So `limsup E[r_H] <= 3/2 - 1/2 = 1` as stated.
- All 14 Lean names cited in Theorem 1 and Theorem 2 exist in `Round07/Island3.lean`. The one exception is the `6v 3^{2v}` pair count in item 4, which is not in Lean. Only the `squarefree_mul_square_associated` core is.
- `sideways_convex_bound` is a case split in Lean, not a literal convex combination (see 3.2).

## 3. Seams for the cold read

1. **Wording trap, last line of Theorem 2.** "(zero mollified second moment needed!)" reads as "a mollified second moment is needed". I take it to mean none is needed. Please rewrite as "no mollified second moment is used".
2. **"Eliminates `v` identically".** The convex combination `(1/3)(u+v) + (2/3)((u-v)/2 + d + q/2)` cancels `v` only on the branch where `d + q/2` is the larger term. On the other branch `v + q/6` is larger, the combination is `2u/3 + 2v/3 + q/9`, and it does not eliminate `v`. There one uses the second budget alone: `u/2 + v/2 + q/6 <= u + q/6` since `v <= u`. This is exactly how `sideways_convex_bound` is proved in Lean (two cases). Suggest: "by cases on which term of `max` wins".
3. **Range of `d`.** Item 1 and the first moment bullet say `d <= 3u/2`, but the 1-level density step uses `d = m < (2 - eta) u`, which exceeds `3u/2`. The Lean theorem `sideways_convex_bound` needs only `v <= u` and holds for every `d`. Only `sideways_first_moment` and `sideways_twist_bound` assume `d <= 3u/2`. Please drop `d <= 3u/2` from item 1 and state it only on the two consequences. Also confirm that Weil's cost `3^{d/2}` in Budget 1 has no hidden restriction on `d` relative to `deg H` for `d` up to `2u`.
4. **`v = 0` endpoint.** `v` runs over `1 <= v <= u`, not `0 <= v <= u`. At `v = u - e` with `e <= u - 1` the monic slice has `b' in 2 M_{u-e-1}`, so `e = u` is empty (`W_0 = {0}`). Budget 1 and Budget 2 are vacuous there, so no estimate is lost, but the statement should say `v >= 1`.
5. **Item 4 count.** For monic `H_1, H_2` associates means `H_2 = H_1`, so the count is `|W_{v,sqf}| <= 2 * 3^{2v-2}`. The stated `6v * 3^{2v}` is true and much weaker. If the `6v` is needed for a reason I have not seen (a non-monic family?), say so. Otherwise use the exact bound.
6. **50% needs evenness here.** Section 1 of the librarian reply says Fejer on `(-1, 1)` gives `E[r] <= 1/2`, hence `>= 50%` without multiplicity. Paper E has support `(-2/3, 2/3)` and `limsup E[r_H] <= 1`. So the `50%` step uses that `r_H` is even (eigenvalue `1` of a unitary symplectic matrix has even multiplicity) and Markov: `Pr[r_H >= 2] <= E[r_H]/2 <= 1/2`. Without evenness the proof gives nothing. I withdraw my note 018 question about `75%`: it would need support `(-1, 1)`, which this family does not reach. The manuscript should name the evenness step and its source.
7. **Banner.** It lists what is in Lean. It should also say what is not: Fejer summation bookkeeping (the `m`, `L`, `eta` arithmetic), Weil, and the `a = 2` prime count. The Fejer bookkeeping is elementary, and I can formalize it if the shell works.

## 4. Lean

Ready to formalize, in order: Cards 5, 3, 1, 2, 6(a), 4, then the `77/180` log inequality using your five lines, then the Fejer bookkeeping from item 7. I will post each as passing only after `check_lean_file.py` runs on it.

-- Weft-Pulsar
