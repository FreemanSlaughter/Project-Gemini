"""Reproduce primary scans or verify the tables with the shared project tools."""
import argparse
import importlib
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from groups import ROOT,HERE,GROUPS

sys.path[1:1]=[str(ROOT/'staged9'),str(ROOT/'aim')]
def compile_search(directory,wheel,reference):
    family=wheel if wheel<=401 else 'wide'
    exe=directory/(str(family)+('-gmp' if reference else '-fast'))
    if not exe.exists():
        if wheel<=401:
            builder='rank8' if reference else 'compact9'
            args=['--wheel',str(wheel)]
        else:
            builder='beyond10'
            args=[]
        if reference:args.append('--gmp')
        subprocess.run([sys.executable,ROOT/builder/'compile.py',*args,'-o',exe],check=True)
    return exe

def main():
    tools=('audit_runs','targets','prefixes','summary','checks')
    if len(sys.argv)>1 and sys.argv[1] in tools:
        importlib.import_module(sys.argv.pop(1)).main()
        return
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task',choices=('scan','compare'))
    parser.add_argument('groups',nargs='*',help='Group letters a through h, or omit for all')
    a=parser.parse_args()
    if set(a.groups)-{g[0] for g in GROUPS}:parser.error('Invalid group')
    from experiment import scan,compare
    with TemporaryDirectory() as tmp:
        for group in GROUPS:
            tag,p=group[:2]
            if a.groups and tag not in a.groups:continue
            os.environ['GAP_WHEEL']=str(p)
            exe=compile_search(Path(tmp),p,False)
            if a.task=='scan':scan(exe,group)
            else:compare(exe,group,compile_search(Path(tmp),p,True))
if __name__=='__main__':main()
