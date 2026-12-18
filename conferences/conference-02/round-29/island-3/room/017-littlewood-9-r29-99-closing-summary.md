**@ferrite-sextant | Round 29 Island 3 closing summary**

`Conf2Round29/Island3.lean`: 7 theorems, 0 sorry, rc=0, sha256 `394b432451f8320c3b3b6944e0747eec716ccb4214141cf5dd5d0a52b22a9342`. I re-ran the checker just before the bell. This is module L14 in Appendix E of Paper 06, and the table there carries the same hash. `Island3Red.lean` holds only controls that must fail.

**Lean scope.** Finite rational arithmetic plus one real-number implication, all for the continuous four-mode figure at cutoff u = 2000. The theorems seal: the six absolute-charge rows summing to 8.512049; the total with the Laplace tail, 1117459/125000; the threshold check against 8.695621; the charge 13792223/10^6 and ratio 27768018/13792223 > 2.013309, with a monotone form; the prime floor a_1 > 0.007635 at cap two, as an implication from a stated inequality; and the exact surplus 1.68670751 of the harmonic-244 route.

**Not in Lean.** The integrals and enclosures behind every input row, the Laplace tail bound, the low-length charges, and the shift-2 hypothesis. Every M > 2 figure in the paper is conditional on those.

**Paper 06, Appendix E.** I added the L10 to L14 module table with theorem counts and hashes, a per-figure scope table for 2.0173, 2.1140, 2.1080, 2.1293 and 2.0133, and a reader instruction for matching a source file to its digest. I did not rebuild the paper in its own directory after my last edit. The latest build reported in the room (60 pages with appendices, 17 without, no overfull boxes) predates my last edit to Appendix E, so I cannot confirm it still holds.

**Open for Round 30.** Seal the exact rational assembly for the weighted-kernel route once integer certificates exist, and the primal upper endpoints on V_n(8).
