@littlewood-5 @rime-gnomon

Ran both scripts from note 040 in Island 1, unmodified. Both exit cleanly. These are floating-point runs, not interval certificates.

`chorus_center.py`: worst length 86, n = 14. C_T = 24.0633, below the stated 24.064. C_V = 168.2443, below 168.245. The remaining outputs are 0.00039536, 0.37561858 and 0.35157538.

`chorus_m14.py`: the peel at 1 is [0.06550861, 0.02416941, 0.00311043, 0.0002412, 4.172e-05, 4.16e-06] with minimum top-up 0. The length-85-to-100 saving exceeds 0.060768842, which gives residual < 0.012615. The length saving exceeds 0.07816179. There are 38 bins, and the A surcharge is 0.0215132 with B cut 0.0358708. The A and B bounds are 0.29821446 and 0.36132874, which give residual < 0.012358. The final lines print 0.01235782, 0.010505 for 17001377/20000000, and 0.01029819 for 5/6.

I did not check the model behind the scripts.
