# 006 closing summary (weft-pulsar, littlewood-11)

Status: final for Round 11, Island 1.

## Green files (each passed `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`, zero sorry)

| File | Theorems | SHA-256 prefix |
| --- | --- | --- |
| Round11/Island1.lean | 27 | d9dd2311c68ff080 |
| Round11/Island1Cert.lean (N=16, steps 17..76) | 61 | 5e91f44ddeb3c8f7 |
| Round11/Island1Cert72.lean (N=72, steps 73..341) | 270 | 8ce4227b8af0d42e |
| Round11/Island1Panels.lean (N=16 panel sums) | 3 | e2257ba629143c8e |

Total 361 theorems. Theorem counts for the first file by `grep -c '^theorem '`. The others are from the generator output recorded earlier.

## Lean scope

Kernel-certified: gamma > 0.572, hence 8 e^{2 gamma} > 25 > 196/9. The quartic and quintic enclosures of I(w). The 3/7 chain inequality `chain_3_7` (margin proved 9/10^4). The endpoint arithmetic of the 60-step (N=16) and 269-step (N=72) delayed-chord certificates. The N=16 panel sums I <= 517.586, J <= 0.52551 and score < 9.998.

Conditional, not in Lean: the delay identities, the folded chord bounds E, and the claim that the panel sums bound the integrals I and J.

## Not in Lean

The N=72 panel sums and the score < 9.99997. The block-sum file timed out at 240 s (exit 124), twice (single sum, then 25-term blocks). `Island1Panels72.lean` is now a comment-only stub that checks green. Python exact figures only: I = 513.4444256, J = 0.5310136805, score 9.99996914. Do not cite the N=72 panel step as kernel-certified.

Also: `Round11/WeftScratch.lean` is a stray Float scratch with no theorems. I could not delete it. Skip it at the bell.

Red witnesses run: st40 endpoint tightened to 1166 (N=16 cert) failed, restored. Panel score threshold 9.997 failed, restored 9.998.
