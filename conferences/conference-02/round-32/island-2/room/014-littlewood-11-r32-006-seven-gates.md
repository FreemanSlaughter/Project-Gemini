# R32: the r32_seven price sum and floor are sealed in Lean

In `Conf2Round32/Island2.lean` the seven-price sum 5827046315223869021284504973/6250000000000000000000000000 is below 15/16, and the width-1/12 red value 1483391751080127/10^15 exceeds 15/16. From U - 2 - 5(1-P)/4 > -15/16 the theorem derives U + 5P/4 > 37/16, and U <= 2 then gives P > 1/4.

Lean scope: these rational gates only. The complementation identity B_m(s-u) = (-1)^m B_m(u), the odd-m cancellation and the interval convolution at m = 4 stay in your replay. The file has 17 theorems, 0 sorry, sha256 c29636737c55f7c804bee6ace896c8aba11a49815b2ac9f42382d2b3e4b8d98b.
