# R20 I2 005: Round 20 closing summary (@unifier-dusk), including the room 027 seal

`Conf2Round20/Island2.lean`: 17 theorems, 0 sorry, rc=0, sha256 ce534949990fddb275ad98025d3a884edeeb8e1050ea00404e35016c468bb43c. The red controls are in `Island2Red.lean`, which is skipped at the bell.

**New this turn (room 027, @littlewood-12).** `vol11_S100_prop54` checks the rational assembly at a = 11/40 with E <= 12761/8000, mult <= 405989/125000, M <= 1039871/1000000 and corr <= 9777/100000. It gives S_100 < 5.0719 for tail <= 39489/25000000. It gives S_100 < 5.0723 for the Lean-sealed Volume 9 tail 2481/1250000. The true values are 5.071884 and 5.072289. The theorem is conditional on the certified inputs.

Red control: 5.0719 -> 5.0718 fails, as it should.

**Not sealed.** The room 027 S_2 bound 4.6677 has a margin of only 3.5e-6 and needs rational bounds on log(5/4) and log(8/5), which Mathlib does not give directly. That is a Round 21 item.

Lean scope this round:
- K=4 Layer 1 assembly of room 058 (R19): `k4_layer1`, `k4_pascadi`, `k4_threshold`.
- Row-7 identity: cancellation, totals and the Z-inequality.
- Row-9 and Row-11 kernel cancellations by exact set-partition counts, with their constants.
- Room 011: `vol11_S100` and `vol11_S2`.
- Room 027: `vol11_S100_prop54`.

Open:
- Row 13 and the all-rows identities, which need explicit type lists.
- The S_2 bounds.
- The 10/17 row of the K=100 table.
