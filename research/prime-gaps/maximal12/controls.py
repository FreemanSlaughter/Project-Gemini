"""Test recovery on known prime gaps with full GMP replay and corrupted file controls."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import subprocess
from joins import prime, check_pair
from search import THRESHOLD

def test(build):
    for p, size in [(147000000481702744573, 966), (101412319996363309069, 1854)]:
        check_pair(p, size)
        # Make the first greedy search end at p, inside a strip.
        start = p-1200
        while not prime(start): start -= 2
        assert p+510 <= start+THRESHOLD < p+size
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            results = []
            for scanner in ('base', 'fast'):
                binary, log = folder/'chain.bin', folder/'chain.txt'
                args = [str(start), str(start+2*(1<<23)+2100), str(THRESHOLD), binary]
                run = subprocess.check_output([build/scanner, *args])
                log.write_bytes(run)
                output = subprocess.check_output([build/'native', *args, log], text=True).split()
                assert output[3]==str(start) and output[5]==output[6] and output[7]=='0'
                inspect = [build/'shortfall', output[3], output[4], binary, output[9], output[5]]
                text = subprocess.check_output(inspect, text=True)
                fields = text.splitlines()[0].split()
                assert fields[:5] == ['PAIR', '3', str(p), str(size), str(p-start)]
                raw = binary.read_bytes()
                results.append((text, raw, output))
                assert raw[0] == 255 and sha256(raw).hexdigest() == output[9]
                # Demand failure on digest mismatch and a freshly hashed invalid step.
                bad = bytes([255, 0, 1])+raw[3:]
                binary.write_bytes(bad)
                for digest, message in [(output[9], 'chain digest mismatch'),
                                        (sha256(bad).hexdigest(), 'out of range step')]:
                    inspect[4] = digest
                    proc = subprocess.run(inspect, capture_output=True, text=True)
                    assert proc.returncode and message in proc.stderr
            assert results[0] == results[1]
            print('Known gap, lower prime, first step, primes replayed per scanner, digest',
                  size, p, p-start, output[6], output[9])
    print('Both builds matched and corruptions rejected')

if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path)
    test(parser.parse_args().build.resolve())
