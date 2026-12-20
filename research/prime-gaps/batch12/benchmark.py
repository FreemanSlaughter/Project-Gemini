"""Time the same overlapping prefix of twelve contiguous production blocks."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,hashlib,csv,subprocess
base=147000004000000000000
width=500000000
binaries=[Path(x).resolve() for x in sys.argv[1:]]
assert len(binaries)==2
emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
emit('block low high pass first threshold links tests excess bytes sha256 original_cpu paired_cpu'.split())
with TemporaryDirectory() as tmp:
    home=Path(tmp)
    for repeat in [1,2]:
        for i in range(12):
            start=base+i*100000000000
            end=start+width
            first=(repeat+i+1)%2
            pairs={}
            for j in [first,1-first]:
                work=home/'data.bin'
                msg=subprocess.check_output([binaries[j],str(start),str(end),'1854',work],text=True)
                header,*hits,trailer=msg.splitlines()
                stats=trailer.split()
                assert int(header.split()[1])<=start<end<=int(header.split()[2])
                assert stats[0]=='DONE' and stats[8]==str(len(hits))
                pairs[j]=[header,hits,stats[:-1],work.read_bytes(),stats[-1]]
            assert pairs[0][:-1]==pairs[1][:-1]
            raw=pairs[0][3]
            emit([i,start,end,repeat,'paired' if first else 'original',1854,*stats[4:9:2],
                  len(raw),hashlib.sha256(raw).hexdigest(),pairs[0][-1],pairs[1][-1]])
            sys.stdout.flush()
