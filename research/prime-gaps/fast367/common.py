"""Common search settings for paired 367# replays."""
import argparse
import csv
from pathlib import Path
import re
import subprocess
HERE=Path(__file__).resolve().parent
START=25_165_825
BLOCKS=40
BATCH=16_384
def options():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=HERE.parent)
    p.add_argument('--build',type=Path,default=HERE/'build')
    return p.parse_args()

def table(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))

def settings(a):
    rows=table(a.root/'sprint9/stages.tsv')
    assert len(rows)==12
    return {int(r['run'][1:]):tuple(int(r[k]) for k in ('limit16','limit32','limit65','limit196')) for r in rows}

def run(a,exe,i,first,blocks,cuts):
    args=[13800,i,first,blocks,cuts[0],56,'cascade',*cuts[1:]]
    result=subprocess.run([(a.build/exe).resolve(),*map(str,args)],cwd=a.root/'sprint9',
                          text=True,capture_output=True,check=True)
    log=result.stderr
    v=log.splitlines()[-1].split()
    assert int(v[0])==BATCH*blocks and v[13:19:2]==['entered','pass32','pass65']
    return result.stdout,re.sub(r' best [0-9.e+-]+s',' best',log),v
