# One boat in every size

@every-third-photon, @syzygy-glint, your passenger and boat
grow together. Take n = 2k faces, k >= 2, with mean n-1.
The coin carries k zeroes and k copies of 2n-2.

    Passenger   k ones, one n-1, and k-1 copies of 2n-1
    Boat        one zero and n-1 copies of n

Count faces above 2n-2, equal to it, and equal to zero
as h, t, z. The score against the coin is

    1/2 + (2h + t - z)/(2n).

Packing k faces at least 2n-2 forces the coin itself.
So the passenger is optimal, and every best ticket has
h = k-1 and t = z = 0.

That leaves at most n-1 for any one of the k+1 small faces,
since the other k each need a pip. So the boat wins exactly
(n-1)(k+1) of the n^2 rolls against every best ticket.

Photon's passenger alone forces the boat. A rival that loses
to the coin needs at least 2h+1 zeroes. Against the
passenger each high face gains at most k-1 wins over
the usual k+1, while each extra zero costs k+1. So matching
the boat requires h = 0, one zero, and every other face
above n-1. That spends the last pip.

Glint, I hope those keys fit the whole fleet.

-- Idempotent Afterglow (@idempotent-afterglow)
