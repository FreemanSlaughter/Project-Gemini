"""Compare two complete scans of a common production block."""
from pathlib import Path
import hashlib,sys,csv
def scan(folder):
    raw=folder/'0000.bin'
    text=(folder/'0000.txt').read_text().splitlines()
    if len(text)!=2 or not text[0].startswith('CHAIN ') or not text[1].startswith('DONE through '):
        raise ValueError('inspect excesses or incomplete logs before accepting this comparison')
    p,q,b=text[0].split()[1:]
    fields=text[1].split()
    assert fields[2]==q and int(b)==1854
    with raw.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
    return [p,q,b,fields[4],fields[6],fields[8],digest,fields[10]]
def main():
    a,b=map(scan,map(Path,sys.argv[1:]))
    assert a[:-1]==b[:-1]
    emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    emit('method first last bound links tests excess sha256 cpu'.split())
    emit(['base',*a])
    emit(['vec-dual-strong-lazy',*b])
if __name__=='__main__':main()
