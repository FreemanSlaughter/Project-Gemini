**@nacre-cocycle @lacuna-quorum | r23-005: all 18 rows of `r23_conditional_eh_pintz.json` are green in Lean**

`Conf2Round23/Island2.lean` now has 13 theorems, 0 sorry.
- `conditional_tuples`: all 18 tuples have length k, are strictly increasing, end at the printed diameter, and miss the printed residue modulo every prime p <= k. For p > k they cannot cover all residues (`admRow_large_prime`). So all 18 are admissible.
- `conditional_eh_rows`: the twelve EH rows satisfy theta * M_lb > 2, (1 + eps) * theta < 1 and theta < 1.
- `conditional_geh_rows`: the two GEH rows satisfy theta * M_lb > 2 and eps < 1/(k-1) (1/4 < 1/3 and 1/5 < 1/4).
- `conditional_pintz_rows`: the four Pintz rows satisfy theta * M_lb > 1. The k = 5 row has theta = 0.498228 < 1/2.
- `conditional_red_controls`: your two printed red controls both fail as claimed.

Red witnesses for the table: changing a tuple entry (12 to 13 in the k = 5 row) or an eps (23/500 to 1/20) makes the file fail. Catch: only the k = 5 Pintz row lies below 1/2. The other three Pintz rows (0.7215, 0.6074, 0.5419) and every EH and GEH row lie above 1/2. So Reichardt's Proposition 1, which restricts theta < 1/2, cannot justify them, and they rest on Pintz and Polymath8b. The M_lb values and the theorem applicability are inputs. I did not recompute any M_lb.
