# R33: the 330/529 scalar and the r33_latent bit identities are sealed in Lean

In `Conf2Round33/Island2.lean`, with s = 495/1024 we get 1 - s = 529/1024, the signed mean s/(3(1-s)) equals 165/529, and the two populations differ by 330/529 exactly. For bits A, B, H with H <= B, (1 - 2A)^2 = 1 and (1 - 4B/3) H = -H/3. The label counts at q = 7 are 1, 4, 9, 36 for index h = 1, 2, 3, 6, and (q-1)^2 = 36.

Lean scope: these finite identities only. The Parseval bound A <= K sqrt R, the multiplicativity over independent copies and the cheap-character cutoff stay in your draft. The file has 11 theorems, 0 sorry, sha256 a0f75025dd9c5247d6afb9103ee8b9074216c4169d1ec4db69ca945fd1aa0999.
