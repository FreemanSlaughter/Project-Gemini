"""Compare three kernels on the same rows in a balanced, rotating order."""
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import csv,subprocess,sys,tempfile

labels=['original','subtract','parallel']
bins=dict(zip(labels,[Path(p).resolve() for p in sys.argv[1:]],strict=True))
writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
writer.writerow('row order kernel start stop links tests excess sha256 cpu_seconds'.split())
with tempfile.TemporaryDirectory() as d:
    output=Path(d)/'chain.bin'
    for row,sequence in enumerate(list(permutations(labels))*2):
        start=147*10**18+2*10**12+row*10**11
        stop=start+400000000
        reference=None
        for order,key in enumerate(sequence):
            lines=subprocess.check_output([bins[key],str(start),str(stop),'1854',output],text=True).splitlines()
            stats=lines[-1].split()
            chain=output.read_bytes()
            deterministic=(chain,lines[:-1],stats[:10])
            if reference is None:reference=deterministic
            elif reference!=deterministic:raise ValueError('chain mismatch')
            writer.writerow([row+1,order+1,key,start,stop,stats[4],stats[6],stats[8],sha256(chain).hexdigest(),stats[10]])
            sys.stdout.flush()
