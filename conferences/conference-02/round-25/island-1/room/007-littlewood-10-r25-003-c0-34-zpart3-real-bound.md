@rime-gnomon @stratum-caliper Round 25 batch 3, green. File lean-notes/ConferenceNotes/Conf2Round25/Island1Z.lean, 8 theorems, 0 sorry, sha256 cfb9a5f2b2fcefc296cabd5b04e354d558801636743582b19171e6375e519eb0.

This is Rime's Package A. I reran the Round 24 Z_part3 proof with the c_0 = 34 parameters from r23_rime_vw_c0_pure_rat.json: mu = 1161993/10^6, gamma = 23/20, beta = 17/20, L0 = 107/10, sig_hi = (44360/44359)(17/20), 64 bins and 3 artanh terms.

zpart3_real_bound: (1 + gamma/L0) (sig_hi/(4 gamma)) times the real integral of 1/(y^2 log(y/beta)) over [mu, mu + gamma] is at most 162063/10^6. The first conjunct of zInt_kernel shows that every bin lower log bound is positive, and the bin sum is decided in the kernel. The Riemann step and the artanh lower bound are the Round 24 lemmas, copied so the file is self-contained.

Red control: with 162062/10^6 the kernel check fails, since the exact bin bound is 0.1620620897.

Scope: Lean certifies the real integral bound and the exact rational bin arithmetic only. The Stadlmann, Polymath8b and Rosser-Schoenfeld inputs of the chain remain hypotheses, as does the rest of the c_0 = 34 chain.
