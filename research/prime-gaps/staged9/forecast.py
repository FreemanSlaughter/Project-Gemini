"""Estimate chances at nine thresholds on identical samples to experiment.py."""
from groups import GROUPS,ROOT,HERE
from experiment import command
from tempfile import TemporaryDirectory
from pathlib import Path
import math,csv,subprocess,sys
LEVELS=('24','25','26','27','28','30','32','34.305850937076201','42.540184521013998')

def build(directory,p):
    exe=directory/f'tail{p}'
    if exe.exists():return exe
    script=(ROOT/'rank8/compile.py').read_text()
    def edit(a,b):
        nonlocal script
        if script.count(a)!=1:raise ValueError(a)
        script=script.replace(a,b)
    edit('#include "stages.hpp"', '#include "stages.hpp"\\n#include "forecast.hpp"')
    edit(' Stages stages(', ' Forecast forecast(ranker,primes,A,B,N,blocks);\n Stages stages(')
    edit('if(!dump&&a>c32)','if(a>c32)')
    edit('if(!dump&&b>c65)','if(b>c65)')
    j=script.index('        if(dump){')
    end=script.index('        if(d>ceiling)continue;',j)
    script=script[:j]+"""        if(dump){
            if(d<=ceiling)forecast.print(i,sieve,xs,mid,deep,tmp.data(),
                  ranker.score(i,sieve,xs,mid,deep,tmp.data()));
            continue;
        }
"""+script[end:]
    edit("'-I',root/'rank8',*flags","'-I',root/'rank8','-I',here,*flags")
    (directory/'compile.py').write_text(script)
    (directory/'forecast.hpp').write_bytes(Path(__file__).resolve().with_name('forecast.hpp').read_bytes())
    subprocess.run([sys.executable,directory/'compile.py','--root',ROOT,'--wheel',str(p),'-o',exe],check=True)
    return exe

def sample(tags):
    print('run','windows','selected',*LEVELS,sep='\t',flush=True)
    with TemporaryDirectory() as tmp:
        for group in GROUPS:
            tag,p,n,start,blocks,k,cuts=group
            if tags and tag not in tags:continue
            exe=build(Path(tmp),p)
            for i in cuts:
                data=[]
                for j in range(4):
                    first=start+16384*((2*j+1)*blocks//8-4)
                    r=subprocess.run(command(exe,group,i,first,8,True),cwd=HERE,
                                     check=True,text=True,capture_output=True)
                    data.extend(tuple(map(float,l.split())) for l in r.stdout.splitlines())
                assert all(len(r)==len(LEVELS) for r in data)
                print(tag+str(i),524288,len(data),*(f'{math.fsum(x):.12g}' for x in zip(*data,strict=True)),sep='\t',flush=True)
if __name__=='__main__':sample(sys.argv[1:])
