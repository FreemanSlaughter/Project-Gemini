# Faster sieve for the 97# prime-gap search

This program accepts the same arguments, covering rows and result formats as [the original search](../search.cpp). It reuses the [154-bit Fermat filter](../vector/test.h). The search is selective. It tests the nearest unsieved candidates on each side only when the number of survivors is at most the cutoff.

## Build and compare

Use an x86-64 Linux machine with GMP, a C++17 compiler, AVX-512F/DQ/IFMA, AVX-512BW and AVX-512 BITALG. Build in this directory.

```sh
g++ -O3 -march=native -std=c++17 ../search.cpp -lgmpxx -lgmp -o ref
g++ -O3 -march=native -std=c++17 search154.cpp -lgmpxx -lgmp -o fast
g++ -O3 -march=native -std=c++17 check.cpp -o check
./check
python3 benchmark.py
python3 benchmark.py --reverse
```

The benchmark reads the frozen cover rows in [rounds/cover](../rounds/cover/). Run the binary from the directory containing the desired `cover/` folder. For example, a short comparison on the first frozen row uses

```sh
cd ../rounds
../fast154/fast 1 2953820000 16 136
```

The arguments give the one-based cover row, first multiplier, number of blocks of 16,384 windows, and cutoff. Keep the whole range below 2^154 including the bound checked at startup. A window starts at B + m × 97#, where the cover determines B. Each window spans 2,850 integers. The search screens candidates after sieving through 7,000 and applies additional GMP checks to high scores.

## Implementation

The [sieve](sieve.h) uses the same eight-offset grouping as the [205-bit implementation](../fast205/sieve.h). The 154-bit variant stores 40 bytes per window and allows fewer initial offsets. It uses a separate header because the other implementation requires more than 320 offsets and writes 48 bytes per window. All strikes within a group touch a 16 KiB plane plus a small guard area. The eight starts for a prime advance together, and a final strike can cross into the next plane. The next plane is cleared before use. A 7,000-byte tail protects the last plane.

The code counts struck offsets with vector byte population counts, using at most 24 groups before widening to 16 bits. It reconstructs five 64-bit words only for selected windows. During screening, it adds offsets to a cached three-limb center with carry propagation.

## Verification

The fixed-seed bitset test checked every bit and offset count for 2,097,152 windows. It exercised 257, 284, 286, 288, 290, 297, 319 and 320 initial offsets, repeated residues, boundary starts and overshoots into the guard. All comparisons passed. The search executable itself accepts 257 through 319 offsets, as in the reference.

The [first benchmark](benchmark.txt) and [reverse-order benchmark](benchmark-reverse.txt) compared 10,223,616 windows per build and run, including the cutoff-zero test. The six nonzero-cutoff cases selected 269,814 windows for 3,579,473 Fermat screens per build and run. All reported candidate lines, counts, best merits and partial histograms agreed after removing elapsed times. The tests included cover row 8 with 154-bit candidates, and row 12 starting at multiplier 1.

## CPU measurements

The table combines both run orders. Throughput is in millions of windows per CPU second. Other searches shared the host and timings may vary.

| Cover row | Cutoff | Original throughput | Optimized throughput | Speedup |
|---|---:|---:|---:|---:|
| 1 | 0 | 4.487 | 7.881 | 1.76× |
| 1 | 136 | 2.320 | 2.949 | 1.27× |
| 2 | 135 | 2.460 | 3.219 | 1.31× |
| 3 | 136 | 2.432 | 3.261 | 1.34× |
| 4 | 137 | 2.449 | 3.203 | 1.31× |
| 8 | 138 | 2.338 | 2.752 | 1.18× |
| 12 | 141 | 2.658 | 3.865 | 1.45× |
| All | Nonzero | 2.432 | 3.168 | 1.30× |
