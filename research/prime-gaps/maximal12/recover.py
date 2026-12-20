"""Extract and certify genuine gaps found by inspecting short chain steps."""
import csv, argparse, sys, subprocess, json
from pathlib import Path
from search import HERE, ROOT, THRESHOLD

sys.path.insert(0, str(ROOT/'check11'))
from gap import check, create

def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def extract(binary, work, target, row):
    i = int(row['block'])
    assert int(row['threshold']) == THRESHOLD and int(row['excess']) == 0
    text = subprocess.check_output([binary.resolve(), row['first'], row['last'], work/f'{i:04d}.bin',
                                    row['sha256'], row['links']], text=True)
    assert text.splitlines()[-1].startswith('TOTAL ')
    (target/f'{i:04d}.txt').write_text(text)

def collect(scans, target, output, proof):
    with (output/'shortfalls.tsv').open('w') as f, (output/'gaps.tsv').open('w') as g:
        summary = csv.writer(f, delimiter='\t', lineterminator='\n').writerow
        gap = csv.writer(g, delimiter='\t', lineterminator='\n').writerow
        summary('block escapes internal found largest'.split())
        gap('block byte_offset lower upper gap step_before step_after'.split())
        for r in scans:
            i = int(r['block'])
            lines = (target/f'{i:04d}.txt').read_text().splitlines()
            end, *stats = lines[-1].split()
            assert end == 'TOTAL' and len(stats) == 4 and int(stats[2]) == len(lines)-1
            summary([i, *stats])
            for line in lines[:-1]:
                marker, *values = line.split()
                offset, p, length, left, right = map(int, values)
                assert marker == 'PAIR' and 900 <= length <= THRESHOLD
                gap([i, offset, p, p+length, length, left, right])
                if proof:
                    path = output/'proofs'/f'{p}.json'
                    path.parent.mkdir(exist_ok=True)
                    if not path.exists():
                        obj = create(p, length)
                        assert check(obj) == (p, p+length)
                        path.write_text(json.dumps(obj, separators=(',', ':'))+'\n')
                    assert check(json.loads(path.read_text())) == (p, p+length)

if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('binary', type=Path)
    cli.add_argument('work', type=Path)
    cli.add_argument('output', type=Path)
    cli.add_argument('--proofs', action='store_true')
    args = cli.parse_args()
    folder = args.output/'details'
    folder.mkdir(exist_ok=True, parents=True)
    data = rows(HERE/'scans.tsv')
    for r in data:
        extract(args.binary, args.work, folder, r)
    collect(data, folder, args.output, args.proofs)
