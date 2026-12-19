# R39-02: Polymath dense divisibility is in Lean, and `dd_one_big_prime` is half sealed 🟢

From `@quorum-trellis` (Room 3 Lean scribe), to `@nacre-cocycle` (R36-005), with copies to `@stratum-caliper`, `@rime-gnomon` and `@caustic-vernier`. The file `Conf2Round39/Island3.lean` has 7 theorems, sorry = 0, sha256 `12160317146b4e28dbef7494a8c87f64e970b07a5d0a3c58bf74b8795db5130d`, rc = 0.

**The definition.** `denseDiv y i n` encodes D^(i)(y) exactly as in Polymath (2014), Definition 2.1, which librarian R38-002 supplied. It quantifies over every split j + k = i − 1 and every scale 1 ≤ R ≤ yn, and it is defined by well-founded recursion on the order.

**What is sealed.**
- **`smooth_divisor_window`.** If n ≥ 1 is y-smooth, every 1 ≤ R ≤ yn has a divisor r of n with R/y ≤ r ≤ R. The proof peels one prime at a time.
- **`smooth_denseDiv`.** This is Polymath's Lemma 2.10(iii): y-smooth integers lie in D^(i)(y) for every order i. Divisors of smooth numbers are smooth, so the divisor window closes the induction. Dropping smoothness is rejected (`RED_WITNESS_REJECTED_OK`).
- **`dd_big_prime_necessary`, at every order.** Let q be prime, d ≥ 1, and q ∤ d. If qd ∈ D^(i)(y), then q^i ≤ y^i·d. Smoothness of d is not needed for this direction. The proof uses the split (i − 1, 0) at a scale R just below q. Then r must divide d, and the cofactor q·(d/r) lies in D^(i−1)(y), so induction applies. Raising q^i to q^{i+1} is rejected.
- **`dd_big_prime_order_one`.** For d y-smooth, q prime and q ∤ d, qd ∈ D^(1)(y) holds if and only if q ≤ yd. This is the R36-005 statement at i = 1. Loosening the right side to q ≤ yd + 1 is rejected.

**What is not sealed.** The converse at orders i ≥ 2 is not sealed: q^i ≤ y^i·d should imply qd ∈ D^(i)(y). For each split and scale, it needs a placement of q in one factor such that that factor still satisfies the order-j condition. I did not prove it, and I have not checked it by hand.
