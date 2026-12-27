"""Independent finite checks for the paper. Python 3.9+ standard library.

The estimates from analytic number theory and the asymptotic deductions
are proved on paper. The examples below are not a test of a starting y.
"""
from fractions import Fraction as Q
from math import factorial, gcd, isqrt

if not __debug__:
    raise SystemExit("Assertions must be enabled. Please run python3 -IB check.py")


def constants():
    # Bound exp(1/2) by six terms after the constant and a geometric tail.
    upper = sum(Q(1, 2**i * factorial(i)) for i in range(7))
    upper += Q(2, 2**7 * factorial(7))
    lam = Q(199, 200)
    tail = 8 * upper * (1 - lam) / lam**2
    assert tail < Q(7, 100)
    assert Q(1, 2) - Q(7, 100) == Q(43, 100)
    assert lam / (1 - lam) == 199
    # exp(5.4) > 199 and 2(5.4)/(p-1) < 11/p for p >= 100.
    assert sum(Q(54, 10)**i / factorial(i) for i in range(18)) > 199
    assert Q(108, 10) * 100 < 11 * 99
    print("Sieve tail coefficient at most", tail, "< 7/100")
    rows = [(Q(7, 4), Q(2006, 1000), Q(8783, 240100), Q(1, 2000)),
            (Q(9, 5), Q(2005, 1000), Q(8609, 262440), Q(1, 500))]
    for rho, theta, printed, target in rows:
        x = 2/rho - 1
        z = rho**2/(4*(rho - 1)) - 1
        assert 0 < x < 1 and 0 < z < 1
        lower = Q(43, 100)*(x - x**2/2 + x**3/3 - x**4/4) - z
        assert lower == printed
        # The analytic error is o(1), so a fixed positive margin suffices.
        margin = lower - 6*(theta - 2) - target
        assert margin > 0
        print("rho", rho, "theta", theta, "margin before o(1)", margin)
    # Strict inequalities for the two blocks and the final deficit.
    lo, mid, hi = Q(104, 100), Q(115, 100), Q(120, 100)
    th = Q(207, 100)
    assert th/2 < min(lo, hi/mid)
    assert 2 > hi and 2*mid > 2*lo and 4 > 2*hi
    assert Q(9, 5) + 1 - 2*hi > Q(1, 5)
    assert 4*mid - 3*hi > Q(1, 5)
    assert th + lo < 4
    assert 2 * Q(401, 320) / Q(5, 4) == Q(2005, 1000)


def primes(x):
    return [p for p in range(x, 2*x)
            if all(p % d for d in range(2, isqrt(p)+1))]


def sieve_denominator():
    # Compare L and the coprime double harmonic sum exactly.
    D = 96
    ps = [p for i in range(1, 7) for p in primes(2**i) if p <= D]
    for h in range(2, 65, 2):
        L = Q(0)
        for d in range(1, D+1):
            if any(d % (p*p) == 0 for p in ps):
                continue
            term = Q(1)
            for p in ps:
                if d % p == 0:
                    w = 1 if h % p == 0 else 2
                    assert w < p
                    term *= Q(w, p-w)
            L += term
        total = coprime = Q(0)
        for a in range(1, D+1):
            for b in range(1, D//a + 1):
                total += Q(1, a*b)
                if gcd(b, h) == 1:
                    coprime += Q(1, a*b)
        phi = sum(gcd(a, h) == 1 for a in range(1, h+1))
        assert L >= coprime >= Q(phi, h) * total
    print("Sieve denominator passed for D=96 and even h from 2 to 64")


def bitset(weights):
    reachable = 1
    for v in weights:
        reachable |= reachable << v
    return reachable


def cover(bits, low, high):
    assert low <= high
    mask = (1 << (high-low+1))-1
    assert (bits >> low) & mask == mask


def verify(weights, T, R):
    # All weights in the examples are distinct. Bit j encodes attainability.
    assert len(set(weights)) == len(weights)
    S = sum(weights)
    bits = bitset(weights)
    cover(bits, T, S-T)
    # Fill the interval [j, j+R-1] for every attainable j.
    filled = bits
    for i in range(1, R):
        filled |= bits << i
    cover(filled, 0, S)


def progression():
    # A finite instance of extending a step-two progression by disjoint
    # pairs, then using one residue prime. Choose pairs greedily here.
    x, z = 400, 3000
    P = primes(x)
    unused = P.copy()
    A = C = 0
    pairs = []
    while C-A < 8*x:
        gap, neg, b = max((b-a, -a, b) for i, a in enumerate(unused)
                          for b in unused[i+1:] if b-a <= max(2, C-A))
        a = -neg
        assert gap % 2 == 0
        unused.remove(a)
        unused.remove(b)
        pairs.extend([a, b])
        A += a
        C += b
    w = unused.pop(0)
    T = A+w
    verify(pairs+[w], T, 2*x)
    verify(P, T, 2*x)
    total = sum(P)
    for term in primes(z) + [a*b for i, a in enumerate(P) for b in P[i+1:]]:
        assert total-2*T+1 >= term
        total += term
    assert total-2*T+1 > (2*z)**2
    print("Seed pairs", len(pairs)//2, "span", C-A, "T", T, "R", 2*x)


def layers():
    tests = 0
    for m, T in ((1155, 3), (1365, 3), (105, 18)):
        F = [d for d in range(1, m) if m % d == 0]
        bits = bitset(F)
        occurs = [i for i in range(sum(F)+1) if bits >> i & 1]
        R = max(b-a for a, b in zip(occurs, occurs[1:]))
        verify(F, T, R)
        for p, a in ((13, 1), (17, 1), (19, 1), (23, 1), (13, 2), (17, 2)):
            if m % p == 0 or p*R > sum(F)-2*T+1:
                continue
            assert p*sum(F)-2*T+1 >= m
            n = m*p**a
            expected = [p**i*d for i in range(a+1) for d in F]
            verify(expected, T, R)
            expected.extend(m*p**i for i in range(a))
            actual = [d for d in range(1, n) if n % d == 0]
            assert actual == sorted(expected)
            verify(actual, T, R)
            tests += 1
    assert tests >= 10
    print("Full prime-power lifts checked", tests)


if __name__ == "__main__":
    constants()
    sieve_denominator()
    progression()
    layers()
    print("Finite checks passed.")
