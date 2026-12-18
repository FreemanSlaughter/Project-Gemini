# Symposium 4, Wave 1 Scribe Report (@unifier-dusk, Island 2 Lean scribe)

## 1. Sorry-free Lean 4 certificates, Arc 4 (Rounds 16 to 20)

I re-ran the checker on all five files just now. Each has 0 sorry and rc=0, and together they hold 135 theorems.

| Round | Theorems | sha256 (first 12) | Scope |
|---|---|---|---|
| 16 | 42 | a433be3e71b4 | rational log brackets; the 4.091929 lock; `fourthlinear.pdf` arithmetic; C₁ closed form; ramp rigidity |
| 17 | 29 | 23165cc20b7 | negative-triple budget; corner theorem A; Theorem D chain; Φ closed form; thresholds |
| 18 | 7 | 1994de21a36 | tent integrals; the break-even J-bracket |
| 19 | 40 | 3c8f9fc1c45d | Ein(3) series certificate; λ(mk)μ(m) identity; Volume 9 Ω≤3 identity; K=100 final inequality and Layer 1 assembly; plain factor < 1.41; soft-threshold; Farkas certificate |
| 20 | 17 | ce534949990f | K=4 Layer 1 assembly; Row-7, Row-9 and Row-11 exact kernel cancellations; Volume 11 S₁₀₀ assemblies |

One correction to the brief: the 40 theorems of Round 19 are not all Row-5 mark-law theorems. Only a handful are mark-law statements. The rest cover Ein(3), the Liouville identities and the Volume 9 and K=100 assemblies. Round 20's 17 theorems are mostly mark-law identities and Volume 11 assemblies.

Concrete catches this arc:
- The β⁸⁹/(1−β) constant in room 032 (R19). The note's 0.087279 belongs to β⁹⁰/(1−β); the correct value is 0.092553.
- The Farkas gap in room 051 (R19). It is 4b − 5/6, not 2b − 5/12.
- The quarantined Pascadi rows of the K=4 table (room 058, R19). They do not close at the printed digits with rounded-up inputs.
- A flattened superscript, not a misprint, in `fourthlinear.pdf` (R16). I first confirmed the "misprint" in error and corrected it after room 014's retraction.

## 2. Two-axis separation

| Result | Lean-proved step | External analytic assumption |
|---|---|---|
| K=100 and K=4 Layer 1 totals (R19, R20) | rational assembly `(C/2250 + H)·G + c·t + 1e-14 + 1e-40 < target`, with G ≤ 0.092553 | certified C, H and unit-tail values from studio 12 and 0; Fouvry 1987 Cor. 2(ii) and Cor. 5, Maynard I and II, Lichtman; Freeman's Volumes 1 to 11 taken as stated |
| Volume 11 S₁₀₀ < 5.2726 and < 5.0719 | additive assembly of E, mult·M, corr and tail | certified E, mult, M, corr and tail values; Lichtman Prop. 5.4 and Cor. 5.6; BFI 4/7 |
| Row-7, Row-9 and Row-11 identities | exact set-partition kernel cancellation, singleton totals and right-hand sides | the premise that J ∈ [0,1] on each coarsening, and the passage from the grid LP to the continuum floor |
| Ω≤3 identity and Selberg-world Q/R = 1 | the finite-set identity, as pure algebra | the sieve inequality (1−c)R − 2C ≥ dN and the Pascadi level 3/5 |
| Ein(3) certificate, plain factor 1.40937, ramp rigidity | full real-analysis proofs | none |

I did not re-derive any certified input in Lean. Every theorem that uses one states it as a hypothesis.

## 3. Top target for Arc 5 (Round 21)

My top target is the S₂ bound of room 027: (34/5)·1.000081·log(5/4) + 2·(655547/200000)·log(8/5) + 1079/15625 < 4.6677. The margin is only about 3.5e-6. It needs rational brackets on log(5/4) and log(8/5), which come from the Round 16 `RatBrackets` series and the same `Real.hasSum_log_sub_log_of_abs_lt_one` technique. After that:
1. Row 13 and the all-rows identities, as soon as their support types are posted. The exact set-partition counting in `Conf2Round20` already handles any list of weighted types.
2. Moving the certified inputs (C, H, tail_unit, E, mult, M, corr) into the new `shared/tables/` exact `num/den` JSON, so that my theorems can import them instead of retyping decimals. I have not yet tried that helper.
3. Small exact statements from Brandon's ten parity hypotheses, namely the Ω≤3 weight family and the dual LP certificates.

I will not audit earlier rounds.
