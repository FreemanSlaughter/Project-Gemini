"""Fast smoke and rejection tests. The PARI proof case requires cypari2."""

from pathlib import Path
from tempfile import TemporaryDirectory
from importlib.util import find_spec
import subprocess
import sys


def run(*args, valid=True):
    proc = subprocess.run(list(map(str, args)), capture_output=True, text=True, check=False)
    if (proc.returncode == 0) != valid:
        raise RuntimeError(f"{args} returned {proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout


with TemporaryDirectory(dir=".") as tmp:
    cert = Path(tmp) / "gap.tsv"
    proof = Path(tmp) / "proof.json"
    for p, g in [(2, 1), (3, 2), (23, 6), (10**28+331, 126)]:
        run("./gapcheck", p, g, cert)
        run(sys.executable, "replay.py", cert)
    if find_spec("cypari2"):
        run(sys.executable, "certify.py", p, g, proof)
        run(sys.executable, "replay.py", cert, proof)
        proof.write_text("[3,5]")
        run(sys.executable, "replay.py", cert, proof, valid=False)
        print("PARI certificate tests passed")
    for p, g in [(2, 3), (23, 8), (101, 0), (1, 1), (2047, 6), (3, 6), (2, -1)]:
        run("./gapcheck", p, g, valid=False)
    lines = cert.read_text().splitlines()
    mr_index = next(i for i, line in enumerate(lines) if "\tM\t" in line)
    for i, new in ((1, "1\tD\t5"), (1, "2\tD\t2"), (mr_index, f"{mr_index}\tM\t1")):
        cert.write_text("\n".join(lines[:i] + [new] + lines[i+1:]))
        run(sys.executable, "replay.py", cert, valid=False)
    cert.write_text("\n".join(lines[:-1]))
    run(sys.executable, "replay.py", cert, valid=False)
    print("Gap tests passed")
