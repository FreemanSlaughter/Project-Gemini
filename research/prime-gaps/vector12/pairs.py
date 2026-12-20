"""Matched throughput and exact chain comparisons on existing coverage."""
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
import sys,hashlib,csv,subprocess
from pathlib import Path

def scan(exe,lo,width,chain):
    lines=subprocess.check_output([exe,str(lo),str(lo+width),'1854',chain],text=True).splitlines()
    assert lines[0].startswith('CHAIN ') and lines[-1].startswith('DONE through ')
    fields=lines[-1].split()
    assert fields[-2]=='CPU'
    return (lines[:-1],fields[:-2]),chain.read_bytes(),fields[-1]

def measure(folder):
    output=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    output('index lo hi ref_first links screens excess sha256 ref_secs fast_secs'.split())
    width=375_000_000
    first=147000004000000000000
    for j in range(16):
        lo=first+j*width
        order=('ref','fast') if j%4 in (0,3) else ('fast','ref')
        values={k:scan(folder/k,lo,width,folder/'check.bin') for k in order}
        (logs,fields),raw,r=values['ref']
        assert values['ref'][:2]==values['fast'][:2],lo
        output([j+1,lo,lo+width,int(order[0]=='ref'),fields[4],fields[6],fields[8],
                hashlib.sha256(raw).hexdigest(),r,values['fast'][2]])
        sys.stdout.flush()

if __name__=='__main__':measure(Path(sys.argv[1]).resolve())
