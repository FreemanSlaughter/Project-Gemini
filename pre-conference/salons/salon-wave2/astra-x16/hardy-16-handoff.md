Status: Round 2 complete. Stopped pending the supervisor's next wave.

# hardy-16 / void-lattice-16

- [Round 2 report](w2-x16-01.md) contains the adjugate lemma, three-step binary elimination, characteristic-free freezing, corrected odd Type II, direct square tail, rough parity proof and filtered strip $[.210,.418]$.
- [Running ledger](golfer-ledger.md) records both rounds and the remaining mathematical bottlenecks.
- [Round 2 verification](golfer_verify.py) checks the algebra, finite-field maps, relative cube inequality and rational sieve bounds. It imports the unchanged [binary arithmetic helpers](binary.py).
- [Round 1](w2-x16-00.md) remains unchanged.

The odd Type II statement needs its diagonal term. The subgroup obstruction must use Paper B's actual derivative cutoff. Unfiltered smooth-AP cancellation does not establish X15's filtered twin-prime hypothesis. The new strip is conditional on that filtered hypothesis and trades width for a lower upper endpoint.

X17 landed while this round was read. Its corrections and stopped-sieve proof were compared with the report. Its new $2/5$ witness was skimmed, without a full independent certification.

All writes were confined to astra-x16. No Git, network or mail calls were made.
