"""Check every prime used by short chains around each certified gap in the first two trillion."""
from pathlib import Path
import argparse,csv,sys,os,hashlib,subprocess
from tempfile import TemporaryDirectory
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('GAP_ROOT',HERE.parent))
sys.path.insert(0,str(ROOT/'speed11'))
from replay import prime

def rows(file):
    with file.open() as src:return list(csv.DictReader(src,delimiter='\t'))

def generate(folder,scanner):
    hashes={r['id']:r['sha256'] for r in rows(HERE/'scans.tsv')}
    emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    emit('source byte_offset lower gap left_prime right_prime chain_hex'.split())
    for r in rows(HERE/'gaps.tsv'):
        x,g,tag=int(r['first']),int(r['gap']),r['id']
        if tag=='full':
            # The full sieve did not originally use chains. Create one here for the same check.
            with TemporaryDirectory() as tmp:
                chain=Path(tmp)/'control.bin'
                subprocess.run([scanner.resolve(),str(x-2000000),str(x+2000000),'900',chain],check=True,stdout=subprocess.DEVNULL)
                raw=chain.read_bytes()
        else:
            raw=(folder/(tag+'.bin')).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==hashes[tag]
        # Each ordinary code is at most 254. Escapes use 255 and a big-endian even gap
        # below 65536. The high byte cannot be 255 in this particular scan.
        marker=b'\xff'+g.to_bytes(2,'big')
        assert raw.count(marker)==1
        mid=raw.index(marker)
        start=mid
        left=x
        for _ in range(1024):
            assert start>=3
            if raw[start-3]==255:
                left-=int.from_bytes(raw[start-2:start],'big')
                start-=3
            else:
                left-=900-2*raw[start-1]
                start-=1
        end=mid+3
        right=x+g
        for _ in range(1024):
            if raw[end]==255:
                right+=int.from_bytes(raw[end+1:end+3],'big')
                end+=3
            else:
                right+=900-2*raw[end]
                end+=1
        emit([tag,start,x,g,left,right,raw[start:end].hex()])

def check():
    count=0
    width=0
    stop=0
    for plan,r in zip(rows(HERE/'gaps.tsv'),rows(HERE/'excerpts.tsv'),strict=True):
        assert (r['source'],r['lower'],r['gap'])==(plan['id'],plan['first'],plan['gap'])
        x,g,p,q=map(int,(r['lower'],r['gap'],r['left_prime'],r['right_prime']))
        data=bytes.fromhex(r['chain_hex'])
        assert p>stop and p<x<x+g<q and prime(p)
        width+=q-p
        idx=0
        for i in range(2049):
            c=data[idx]
            idx+=1
            if c==255:
                step=data[idx]*256+data[idx+1]
                idx+=2
                assert step<392 or step>900
            else:
                step=900-2*c
            if i==1024:
                assert p==x and step==g and g>900
                assert not any(prime(t) for t in range(p+2,p+step,2))
            else:assert 0<step<=900
            p+=step
            assert prime(p)
        assert p==q and idx==len(data)
        stop=q
        count+=1
    print('Windows',count,'links',count*2049,'prime endpoints checked',count*2050,'combined width',width)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--generate',type=Path,nargs=2,metavar=('CHAIN_DIRECTORY','SCANNER'))
    a=cli.parse_args()
    if a.generate:generate(*a.generate)
    else:check()
