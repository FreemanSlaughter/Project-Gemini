"""Larger variance sample for #A_D, to separate 2(1 - 3^(k-d)) from the
rational-square correction. Usage: var_big.py n d samples seed"""
import random
import sys
sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from level_check import run

if __name__ == "__main__":
    n, d, samples, seed = (int(x) for x in sys.argv[1:5])
    run(n, 1, d, samples, random.Random(seed))
