"""Run end-to-end controls on the exact scanner binary supplied as the first argument."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,hashlib
from replay import check,prime,require

start=147*10**18
gap1854=101412319996363309069
gap1550=18361375334787046697
cases=[
    (gap1854+7,gap1854+1850,1852,[(1854,gap1854,gap1854+1854)]),
    (gap1854+7,gap1854+1850,1854,[]),
    (gap1550,gap1550+1550,1548,[(1550,gap1550,gap1550+1550)]),
    (gap1550,gap1550+1550,1550,[]),
    (2**64-50000,2**64+50000,188,None),
    (start,start+200000,198,None),
    (start+3,start+2**23+72463,1050,'chain'),
    (start,start+2**23+3507,1854,'chain')
]
def run(exe,low,high,threshold,expected,home,native):
    chain=home/'result.bin'
    log=home/'result.txt'
    with log.open('w') as out:
        subprocess.run([exe,*map(str,(low,high,threshold)),chain],stdout=out,check=True)
    first,last,hits,links,examined=check(low,high,threshold,chain,log)
    require(links==examined,'unexpected subsampling')
    if expected is None:
        primes=[v for v in range(first,last+1,2) if prime(v)]
        expected=[(b-a,a,b) for a,b in zip(primes,primes[1:]) if b-a>threshold]
    if expected!='chain':require(expected==hits,'missed excess gap or false positive')
    raw=chain.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if native:
        cmd=[native,str(low),str(high),str(threshold),chain,log]
        for stride in (1,37):
            sampled=examined if stride==1 else check(low,high,threshold,chain,log,stride)[4]
            options=[] if stride==1 else ['--stride',str(stride)]
            output=subprocess.check_output(cmd+options,text=True)
            target=[low,high,threshold,first,last,links,sampled,len(hits),len(raw),digest]
            require(output.split()==list(map(str,target)),'native replay disagrees')
        for bad in (raw[:-1],raw+b'\xff',b'\xff\x00\x01'+raw):
            chain.write_bytes(bad)
            failure=subprocess.run(cmd+['--stride','37'],text=True,capture_output=True)
            require(failure.returncode!=0,'malformed chain accepted')
        chain.write_bytes(raw)
    print(low,high,threshold,links,len(hits),digest,sep='\t',flush=True)
if __name__=='__main__':
    print('low','high','threshold','links','excess','sha256',sep='\t')
    with TemporaryDirectory() as t:
        native=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else None
        for args in cases:run(Path(sys.argv[1]).resolve(),*args,Path(t),native)
