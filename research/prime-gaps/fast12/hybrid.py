"""Combine separately testable scanner changes in a fixed order."""
import argparse,subprocess,sys,os,runpy
from pathlib import Path
here=Path(__file__).resolve().parent
root=Path(os.environ.get('GAP_ROOT',here.parent))
def module(folder,name):
    path=Path(os.environ.get("PILOTS",root))/folder
    if 'PILOTS' in os.environ: path/='release'
    return runpy.run_path(str(path/name))['transform']
def generate(mode):
    src=(root/'speed11/sparse.cpp').read_text()
    for part in mode.split('-'):
        if part=='base':continue
        if part=='vec':src=module('vector12','transform.py')(src)
        elif part=='dual':src=module('batch12','patch.py')(src)
        elif part=='strong':src=module('strong12','patch.py')(src)
        elif part=='lazy':src=module('presieve12','build.py')(src)
        elif part.startswith('mix'):
            src=module('presieve12','build.py')(src)
            src=runpy.run_path(str(here/'layers.py'))['transform'](src,int(part[3:]))
        elif part.startswith('tail'):
            src=runpy.run_path(str(here/'patch.py'))['transform'](src,int(part[4:]))
        else:raise ValueError(part)
    return src
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('mode')
    cli.add_argument('-o',type=Path)
    a=cli.parse_args()
    src=generate(a.mode)
    if a.o:
        subprocess.run(['g++','-std=c++17','-O3','-march=native','-x','c++','-','-o',a.o],input=src,text=True,check=True)
    else:print(src,end='')
