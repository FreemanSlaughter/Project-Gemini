"""Check two-block retries and partial tails against the hybrid and native replay."""
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import hashlib
import subprocess
import sys

def run(build,native):
    source=(build/'trial.cpp').read_text()
    key='int pass=interleave(candidate,active)&active;'
    assert source.count(key)==source.count('strict=true;')==1
    source=source.replace(key,'int pass=strict?(interleave(candidate,active)&active):(active&65535);')
    source=source.replace('strict=true;',r'std::cerr<<"retry\n"; strict=true;')
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-x','c++','-','-o',build/'inject'],
                   input=source,text=True,check=True)
    emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    emit('low high threshold retries steps excess base_tests injected_tests sha256'.split())
    start=147000004000000000000
    g966=147000000481702744573
    g1854=101412319996363309069
    cases=[(start,2**24-131072,1854,1,[]),
           (start,2**24+500000,1854,2,[])]
    for left,gap in ((g966,966),(g1854,1854)):
        cases.extend([(left-9000000,10000000,gap-2,1,[f'GAP {gap} {left} {left+gap}']),
                      (left-9000000,10000000,gap,1,[])])
    with TemporaryDirectory() as tmp:
        chain,log=Path(tmp)/'probe.bin',Path(tmp)/'probe.txt'
        for low,width,k,retries,expected in cases:
            high=low+width
            args=[str(low),str(high),str(k),chain]
            results=[]
            for name in ('base','trial','inject'):
                scan=subprocess.run([build/name,*args],capture_output=True,text=True,check=True)
                fields=scan.stdout.splitlines()
                count=scan.stderr.splitlines().count('retry')
                assert count==(retries if name=='inject' else 0)
                assert fields[1:-1]==expected
                results.append((chain.read_bytes(),fields[:-1],int(fields[-1].split()[6])))
            assert results[0]==results[1] and results[0][:2]==results[2][:2]
            assert results[0][2]<results[2][2]
            # Check the rebuilt bytes, which are identical to both clean builds.
            log.write_text(scan.stdout)
            checked=subprocess.check_output([native,*args,log],text=True).split()
            digest=hashlib.sha256(results[2][0]).hexdigest()
            assert checked[:3]==args[:3] and checked[5]==checked[6]
            assert int(checked[7])==len(expected) and checked[9]==digest
            emit([low,high,k,retries,checked[5],len(expected),results[0][2],results[2][2],digest])

if __name__=='__main__':
    run(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
