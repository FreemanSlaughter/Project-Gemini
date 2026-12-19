"""Compare both implementations on the 16,384-window block containing each run's best result."""
import csv
import re
import subprocess
import tempfile
from pathlib import Path
from review import HERE, ROOT, BATCH, RUNS


def compile_one(source,program):
    subprocess.run(['g++','-std=c++17','-O3','-march=native',source,
                    '-lgmpxx','-lgmp','-o',program],check=True)


def run(binary,row,first,cut):
    result = subprocess.run([binary,str(row),str(first),'1',str(cut)],cwd=HERE,check=True,
                            text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    log = re.sub(r' best [0-9.e+-]+s',' best',result.stderr)
    return result.stdout,log


def main():
    with (HERE/'results.tsv').open() as f:
        data = list(csv.DictReader(f,delimiter='\t'))
    with tempfile.TemporaryDirectory() as path:
        path = Path(path)
        for prefix,(p,n,start,blocks,cuts) in RUNS.items():
            if p==137:
                reference,fast = ROOT/'rounds/search205.cpp',ROOT/'fast205/search205.cpp'
            else:
                reference,fast = ROOT/'search.cpp',ROOT/'fast154/search154.cpp'
            compile_one(reference,path/'ref')
            compile_one(fast,path/'fast')
            for row,cut in cuts.items():
                name = prefix+str(row)
                best = next(hit for hit in data if hit['run']==name)
                first = start+BATCH*((int(best['multiplier'])-start)//BATCH)
                result = run(path/'ref',row,first,cut)
                if result != run(path/'fast',row,first,cut):
                    raise ValueError(f'Different builds disagree on {name}')
                pairs = {tuple(line.split()[2:4]) for line in result[0].splitlines()}
                if (best['first_prime'],best['second_prime']) not in pairs:
                    raise ValueError(f'Missing gap in {name}')
                print(name,first,first+BATCH-1,'matched, including gap',best['gap'],flush=True)


if __name__=='__main__':
    main()
