"""Two lower bounds for the constant coefficient of a nonnegative polynomial."""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import argparse
import json


def verify(condition, message):
    if not condition:
        raise SystemExit("FAIL " + message)


def falling(k, j):
    return prod(k-i for i in range(j))


def rat(x):
    return {"num": x.numerator, "den": x.denominator}


def moments(weights):
    return [sum(Q(w)*falling(k, j) for k, w in weights.items()) for j in range(4)]


def score(a):
    return a[0]-a[1]+(5*a[2]-a[3])/12


def check(red):
    # Equality of cubics at four arguments suffices for the identity.
    for k in range(4):
        verify(score(moments({k: 1})) == -Q((k-1)*(k-3)*(k-4), 12), "cubic")
    weights = {1: 49, 3: 3, 4: 2}
    a = moments(weights)
    verify(a == [54, 66, 42, 66] and score(a) == 0, "boundary distribution")
    eps = Q(2, 9) if red else Q(1, 5)
    floor = (4-18*eps)/12
    verify(floor > 0, f"margin {floor} at epsilon={eps}, twin-free witness {weights}")
    verify(floor == Q(1, 30), "20 percent")
    # For k>=4 the second node alone contributes k/4 >= 1.
    costs = [Q(k, 4)*(1+3*Q(1, 3)**(k-1)) for k in range(1, 5)]
    verify(costs == [1, 1, 1, Q(10, 9)], "two insertion nodes")
    X = 10000
    L = Q(2)
    omega = [0]*(2*X+3)
    for q in range(2, len(omega)):
        if omega[q] != 0:
            continue
        r = q
        while r < len(omega):
            for m in range(r, len(omega), r):
                omega[m] += 1
            r *= q
    counts = {}
    for p in range(X+1, 2*X+1):
        if omega[p] == 1:
            k = omega[p+2]-1
            counts[k] = counts.get(k, 0)+1
    w = {k: c*L**(-k) for k, c in counts.items()}
    def derivative(t):
        return sum(k*v*t**(k-1) for k,v in w.items() if k)
    total = sum(w.values())
    cubic = score(moments(w))
    nodes = total-(3*derivative(Q(1,3))+derivative(Q(1)))/4
    verify(0 < cubic <= w[0] and 0 < nodes <= w[0], "finite interval")
    limit = 2*X+2
    largest = [0]*(limit+1)
    phi = list(range(limit+1))
    for q in range(2, limit+1):
        if omega[q] == 1:
            for m in range(q, limit+1, q):
                largest[m] = q
                phi[m] -= phi[m]//q
    inserted = [Q(0), Q(0)]
    points = [Q(1,3), Q(1)]
    h = [Q(1)]*(limit+1)
    for m in range(2, limit+1):
        k = omega[m]-1
        if k:
            h[m] = L**(-k)*(1-Q(k,4)*(1+Q(3)**(2-k)))
    R = [0]*(limit+1)
    for d in range(1, limit+1):
        for m in range(2*d, limit+1, d):
            h[m] -= h[d]
        if omega[d] == 1:
            verify(h[d] == 0, "prime coefficient")
        for m in range(((X+2)//d+1)*d, limit+1, d):
            if omega[m-2] != 1:
                continue
            R[d] += 1
            b = m//d
            if omega[d] == 1 and d <= largest[b]:
                mult = 1-int(d == largest[b])
                rest = b
                while rest % d == 0:
                    mult += 1
                    rest //= d
                for i,t in enumerate(points):
                    inserted[i] += mult/L*(t/L)**(omega[b]-1)
    verify(inserted == [derivative(t) for t in points], "insertion with ties")
    Y = 79
    coeff = 1+sum(h[d]/phi[d] for d in range(3,Y+1,2))
    small = sum(h[d]*(R[d]-Q(R[1],phi[d])) for d in range(3,Y+1,2))
    large = sum(h[d]*R[d] for d in range(Y+1,limit+1))
    verify(R[1]*coeff+small+large == nodes, "divisor split")
    return dict(tier="Elementary algebra and exact rational arithmetic",
                framework="Nonnegative weights. Proposed prime estimates open.",
                epsilon=rat(eps), lower_fraction=rat(floor), threshold=rat(Q(2,9)),
                boundary_weights={str(k): rat(v) for k,v in weights.items()},
                boundary_moments=list(map(rat,a)), costs=list(map(rat,costs)),
                test=dict(X=X,L=rat(L),counts={str(k):v for k,v in counts.items()},
                          inserted=list(map(rat,inserted)), P=R[1], Y=Y,
                          C=rat(coeff), E=rat(small), G=rat(large),
                          total=rat(total), cubic=rat(cubic), nodes=rat(nodes)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = check(args.red)
    path = Path(__file__).with_suffix(".json")
    if args.write:
        path.write_text(json.dumps(data, indent=2)+"\n")
    verify(json.loads(path.read_text()) == data, "replay mismatch")
    print("PASS", data["test"])
