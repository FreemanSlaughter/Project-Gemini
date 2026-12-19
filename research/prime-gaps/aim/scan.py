"""Run one search group. This overwrites the named group's logs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import groups
from groups import GROUPS

PACKED = getattr(groups,"PACKED",{})
HERE = Path(groups.__file__).resolve().parent
ROOT = Path(os.environ.get('GAP_ROOT',HERE.parent))


def build(wheel,early,output,gmp=False,model=False):
    if early or model:
        cmd = [sys.executable,ROOT/'filter5/build.py','--engine',ROOT/'highengine',
               '--wheel',str(wheel),'-o',output]
        if gmp:
            cmd.append('--gmp')
        if model:
            cmd.extend(['--model','--include24'])
    else:
        flags = [f'-DPRIMORIAL_BOUND={wheel}']
        if wheel>139:
            flags.append('-DPROFILE331')
        if gmp:
            flags.append('-DREFERENCE_GMP')
        cmd = ['g++','-O3','-std=c++17','-march=native',*flags,
               ROOT/'highengine/search.cpp','-lgmpxx','-lgmp','-o',output]
    subprocess.run(cmd,check=True)


def build_packed(output,wheel=359):
    subprocess.run([sys.executable,ROOT/'cheap6/make.py','--root',ROOT,
                    '--packed','--wheel',str(wheel),'-o',output],check=True)


def arguments(binary,length,k,first,blocks,cut,early):
    extra=[early] if early else []
    return [binary,*map(str,[length,k,first,blocks,cut,*extra])]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('group',choices=[row[0] for row in GROUPS])
    parser.add_argument('--binary',type=Path,help='Use a matching prebuilt search binary')
    opt = parser.parse_args()
    group,p,n,start,blocks,early,cuts = next(r for r in GROUPS if r[0]==opt.group)
    logs = HERE/'logs'
    logs.mkdir(exist_ok=True)
    with TemporaryDirectory() as temp:
        program = opt.binary.resolve() if opt.binary else Path(temp)/'search'
        if not opt.binary:
            if group in PACKED:
                build_packed(program,p)
            else:
                build(p,early,program)

        def launch(entry):
            row,cut=entry
            tag=group+str(row)
            cmd=arguments(program,n,row,start,blocks,cut,early)
            cmd.extend(map(str,PACKED.get(group,())))
            with (logs/(tag+'.txt')).open('w') as out,(logs/(tag+'.log')).open('w') as err:
                subprocess.run(cmd,cwd=HERE,check=True,stdout=out,stderr=err)
            print('Finished',tag,flush=True)

        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(launch,cuts.items()))


if __name__=='__main__':
    main()
