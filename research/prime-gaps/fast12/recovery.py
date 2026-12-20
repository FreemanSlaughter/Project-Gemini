"""Force false positives in the exact high range and independently verify the repaired chains."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv,subprocess,sys,hashlib
from hybrid import generate,root
sys.path.insert(0,str(root/'speed11'))
from replay import check
def run():
    build=Path(sys.argv[1]).resolve()
    source=generate('vec-dual-strong-lazy')
    key='int pass=fermat(candidate)&active;'
    assert source.count(key)==1
    # All active lanes survive on the tentative pass. At least one selected
    # composite per block is needed to exercise the fallback, checked below.
    source=source.replace(key,'int pass=strict?(fermat(candidate)&active):(active&255);')
    old='strict=true;'
    assert source.count(old)==1
    source=source.replace(old,'std::cerr<<"retry\\n"; strict=true;')
    test=build/'inject'
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-x','c++','-','-o',test],input=source,text=True,check=True)
    output=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    output('low high threshold retries steps hits base_tests injected_tests sha256'.split())
    with TemporaryDirectory() as tmp:
        a=Path(tmp)/'probe.bin'
        b=Path(tmp)/'probe.txt'
        for low,span,t in [(147000004000000000000,2**23+553291,1854),
                           (147000004000123456789,1000000,244),
                           (147000023999999000000,1000000,402),
                           (147000000481702244573,1000000,964),
                           (147000000481702244573,1000000,966),
                           (101412319996362809069,1000000,1852),
                           (101412319996362809069,1000000,1854)]:
            high=low+span
            data=[]
            for exe in (build/'base',build/'fast',test):
                scan=subprocess.run([exe,str(low),str(high),str(t),a],capture_output=True,text=True,check=True)
                b.write_text(scan.stdout)
                count=scan.stderr.splitlines().count('retry')
                blob=a.read_bytes()
                fields=scan.stdout.splitlines()
                data.append((blob,fields[:-1],int(fields[-1].split()[6]),count))
            assert data[0][:2]==data[1][:2]==data[2][:2] and data[0][2]==data[1][2]
            assert count==(2 if span>2**23 else 1) and data[0][2]<data[2][2]
            _,_,hits,n,examined=check(low,high,t,a,b)
            assert examined==n
            if low==147000000481702244573:assert len(hits)==(t==964)
            if low==101412319996362809069:assert len(hits)==(t==1852)
            output([low,high,t,count,n,len(hits),data[0][2],data[2][2],hashlib.sha256(blob).hexdigest()])
if __name__=='__main__':run()
