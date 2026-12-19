"""Run short samples of each row at the start and end of its range."""
from pathlib import Path
import sys
import subprocess
import csv
from tempfile import TemporaryDirectory

def scores(name):
    with Path(name).open() as f:
        return list(csv.DictReader(f,delimiter=' '))

def main():
    src=Path(sys.argv[1] if len(sys.argv)>1 else '../highengine/search.cpp').resolve()
    with TemporaryDirectory() as tmp:
        binary=Path(tmp)/'bench'
        subprocess.run(['g++','-O3','-std=c++17','-march=native',src,'-lgmpxx','-lgmp','-o',binary],check=True)
        print('row\tcutoff\twindows\tselected\tscreens\tcpu_seconds\tmodeled_record_per_cpu_s\tmodeled_previous_best_per_cpu_s')
        for hi,lo in zip(scores('merit42.txt'),scores('merit30.txt'),strict=True):
            row=hi['row']
            cut=hi['cutoff']
            windows=selected=screens=seconds=0
            for first in (15000000,711320000-64*16384):
                cmd=[binary,'4400',row,str(first),'64',cut]
                p=subprocess.run(cmd,check=True,text=True,capture_output=True)
                a=p.stderr.splitlines()[-1].split()
                windows+=int(a[0])
                selected+=int(a[2])
                screens+=int(a[4])
                seconds+=float(a[8][:-1])
            def model(res):
                return f"{float(res['model_hits_per_center'])*windows/seconds:.6g}"
            print(row,cut,windows,selected,screens,f'{seconds:.7f}',model(hi),model(lo),sep='\t',flush=True)
if __name__=='__main__':main()
