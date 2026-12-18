# Exact degree-eight charges at six and eight parts

Write G(t) = 31t^2/16 - 23t^4/8 + 3t^6 - t^8. For labelled parts of
sum one, Q is the alternating subset sum of G((1/2-s)_+) at subset
total s. Complementation for even length gives half the alternating sum
of the full polynomial. In centered coordinates this is half the value
at zero after applying D_x f(t) = f(t+x/2)-f(t-x/2) once per part.
Pair the steps to keep only the even powers. Six steps give
prod(x_i) (2160 - 1680 sum(x_i^2) - 20160 t^2). Consequently

* Q6 = prod(x_i) (1080 - 840 sum(x_i^2)) >= 240 prod(x_i).
* Q8 = -20160 prod(x_i). Its positive part vanishes.

For minimum part a with ka<1, write x_i = a + (1-ka) z_i and
integrate Q/(k! prod(x_i)) on the coordinate simplex. Its volume
is (1-ka)^(k-1)/(k-1)!. The uniform mean of sum(z_i^2) is 2/(k+1),
by integrating k(k-1)t^2(1-t)^(k-2). Hence the mean sum(x_i^2) is
ka^2+2a(1-ka)+(1-ka)^2 2/(k+1). Signed charges at a=0 are 7/720
and -1/10080. At a=1/9 they are 209/4723920 and -1/48212327520.
These values use G as written, before any renormalization.

Conf2Round27/CenteredMoments.lean proves the actual truncated sums (trunc6,
trunc8) and rational gates. The integration argument above is separate.
Replay python3 -B r27_centered.py. --red sets Q8 to zero and --red-six
drops the sum of squares. Both must fail on equal parts.
