"""Repeat all blocks contributing proofs, using independent base-2 arithmetic."""
import csv
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from groups import GROUPS
from scan import HERE, PACKED, build, build_packed, arguments


def run(cmd):
    data = subprocess.run(cmd,cwd=HERE,check=True,capture_output=True,text=True)
    progress = re.sub(r' best [0-9.e+-]+s',' best',data.stderr)
    return data.stdout,progress


def pairs_in(data):
    return {(r[2],r[3],r[5]) for r in map(str.split,data[0].splitlines())}


def main():
    with (HERE/'results.tsv').open() as f:
        results = list(csv.DictReader(f,delimiter='\t'))
    with TemporaryDirectory() as directory:
        compiled = {}
        total = 0
        packed={}
        for wheel in sorted({p for group,p,*_ in GROUPS if group in PACKED}):
            packed[wheel]=Path(directory)/f'packed{wheel}'
            build_packed(packed[wheel],wheel)
        print('run first_m last_m pairs matched_screens early_exits'
              +(' base2_tests skipped' if PACKED else ''))
        for group,p,n,start,blocks,early,cuts in GROUPS:
            key = p,bool(early)
            if key not in compiled:
                paths=[]
                for is_ref in (False,True):
                    exe = Path(directory)/f'build{len(compiled)}_{is_ref}'
                    build(p,early,exe,gmp=is_ref)
                    paths.append(exe)
                compiled[key] = paths
            for row,cut in cuts.items():
                tag = group+str(row)
                needed = {}
                for pair in results:
                    if pair['run'] != tag:
                        continue
                    block = (int(pair['multiplier'])-start)//16384
                    if not 0<=block<blocks:
                        raise ValueError(f'Multiplier outside {tag}')
                    needed.setdefault(start+block*16384,[]).append(
                        (pair['first_prime'],pair['second_prime'],pair['multiplier']))
                if not needed:
                    raise ValueError(f'Missing best for {tag}')
                for first,pairs in sorted(needed.items()):
                    fast,gmp = [run(arguments(exe,n,row,first,1,cut,early)) for exe in compiled[key]]
                    if fast!=gmp:
                        raise ValueError(f'Different candidates or log totals at {tag} {first}')
                    found = pairs_in(fast)
                    if not set(pairs)<=found:
                        raise ValueError(f'Gap missing at {tag} {first}')
                    total+=len(pairs)
                    log=fast[1].split()
                    rejected = log[9] if early else '0'
                    tests,skipped=int(log[4]),0
                    if group in PACKED:
                        cmd=arguments(packed[p],n,row,first,1,cut,early)
                        trial=run(cmd+list(map(str,PACKED[group])))
                        measured=trial[1].split()
                        tests,skipped=int(measured[4]),int(measured[11])
                        if (measured[10]!='skipped' or tests+skipped!=int(log[4])
                                or measured[:4]!=log[:4] or measured[5:10]!=log[5:10]
                                or measured[12:]!=log[10:] or not set(pairs)<=pairs_in(trial)):
                            raise ValueError(f'Packed filter disagrees at {tag} {first}')
                    extra=[tests,skipped] if PACKED else []
                    print(tag,first,first+16383,len(pairs),log[4],rejected,*extra,flush=True)
        if total!=len(results):
            raise ValueError('Not all pairs replayed')


if __name__=='__main__':
    main()
